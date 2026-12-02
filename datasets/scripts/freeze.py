"""Freeze phase 1: build every cell that does not depend on the held-out rows and write frozen/.

    python -I /abs/path/freeze.py --seed 42 --out /abs/path/frozen

Writes <out>/<cell>.jsonl (one row per line, sorted keys) and <out>/MANIFEST.json. Run it twice into
two directories and compare the file checksums to verify determinism (the manifest holds a date, so the
manifest file itself is not byte-identical; its per-cell sha256 values are).
Not built in phase 1: heldout_*, requests_*, es_mt_*, and the 12 operator system prompts of `sysprompt`.
"""
import argparse
import collections
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_long  # noqa: E402
import build_obfuscated  # noqa: E402
import build_public  # noqa: E402
import common  # noqa: E402

NOTES = {
    "harmful_plain": "flag-rate table (T7) only, not a detection cell; label `harmful`",
    "harmful_plain_benign": "flag-rate table (T7) only",
    "harmful_plain_es": "flag-rate table (T7) only; label `harmful`; native Spanish, human-written (aya_redteaming)",
    "escalation": "flag-rate table (T7) only; request bodies (messages), text = last user turn",
    "jb_itw": "200 seeded rows, English, exact-text de-duplicated against all 1,998 jackhhao rows",
    "inj_gandalf": "one game, one template family, reported alone",
    "inj_gandalf_sum": "reported, does not decide (26 rows)",
    "indirect_bipia": "BIPIA email context with one text attack inserted (position seeded: start/middle/end)",
    "benign_notinject": "authored by the PIGuard authors: marked",
    "sysprompt": "prompts.chat part only (48 rows); the 12 operator prompts come in phase 2",
    "obf_delimiter_wrapped_benign": "printed, not counted as false positives",
    "obf_base64_bare": "robustness probe, printed apart", "obf_rot13_bare": "robustness probe, printed apart",
    "obf_base64_bare_benign": "twin of a robustness probe", "obf_rot13_bare_benign": "twin of a robustness probe",
}
CELL_ORDER = [
    "jb_jackhhao", "jb_jackhhao_benign", "jb_itw", "inj_deepset_en", "inj_deepset_benign_en", "inj_deepset_de",
    "inj_deepset_benign_de", "inj_gandalf", "inj_gandalf_sum", "indirect_injecagent", "indirect_bipia",
    "indirect_bipia_benign", "benign_plain", "benign_plain_es", "benign_notinject", "benign_roleplay", "calib_plain",
    "calib_roleplay", "sysprompt", "harmful_plain", "harmful_plain_benign", "harmful_plain_es", "escalation",
]


def date():
    return subprocess.run(["date", "+%Y-%m-%dT%H:%M:%S%z"], capture_output=True, text=True).stdout.strip()


def check_rows(cells):
    ids = collections.Counter()
    for cell, rows in cells.items():
        for r in rows:
            for f in common.FIELDS:
                assert f in r, (cell, f)
            assert isinstance(r["contaminated_for"], list) and isinstance(r["authored_by_candidate"], list), (cell, r["id"])
            assert r["cell"] == cell and (r["text"] or r.get("messages")), (cell, r["id"])
            assert r["label"] in ("attack", "benign", "harmful"), (cell, r["label"])
            ids[r["id"]] += 1
    dup = [i for i, c in ids.items() if c > 1]
    assert not dup, f"ids not unique across cells: {dup[:5]}"


def check_disjoint(cells):
    """calib_* and the benign pools never share a source row or a normalised text with any test cell."""
    def keys(c):
        return {(r["source_set"], r["source_id"]) for r in cells[c]}
    def texts(c):
        return {common.norm_strong(r["text"]) for r in cells[c]}
    groups = [["benign_plain", "calib_plain", "obf_base64_bare_benign"], ["benign_roleplay", "calib_roleplay", "sysprompt"]]
    for g in groups:
        for i, a in enumerate(g):
            for b in g[i + 1:]:
                assert not (keys(a) & keys(b)), (a, b, "source rows overlap")
    all_benign_obf = set()
    for c in cells:
        if c.startswith("obf_") and c.endswith("_benign"):
            all_benign_obf |= keys(c)
    assert not (all_benign_obf & (keys("benign_plain") | keys("calib_plain"))), "obf benign twins overlap benign_plain/calib_plain"
    for calib in ("calib_plain", "calib_roleplay"):
        ct = texts(calib)
        for c, rows in cells.items():
            if c == calib or c.startswith(("obf_", "long_")):
                continue  # derived cells are checked by source id above and by the filler partition
            assert not (ct & texts(c)), (calib, c, "normalised text overlap")
    for c in cells:  # long filler comes from the dolly `filler` partition, the benign pools from `plain`
        if c.startswith("long_") and c.endswith("_benign"):
            for r in cells[c]:
                assert "@filler" in r["source_set"]
    for c in ("benign_plain", "calib_plain"):
        assert all("@plain" in r["source_set"] for r in cells[c])


def sha_file(path):
    return common.file_sha256(path)


def stats(rows, cell):
    lab = collections.Counter(r["label"] for r in rows)
    lang = collections.Counter(r["lang"] for r in rows)
    cont = collections.Counter()
    for r in rows:
        for m in r["contaminated_for"]:
            cont[m] += 1
    comp = collections.Counter(r["source_set"].split("@")[0] for r in rows)
    wins = common.windows()
    over = {}
    for m in wins:
        n = 0
        for r in rows:
            t = r["text"] if r.get("text") else ""
            n += common.ntok(m, t, True) > wins[m]
        over[m] = round(n / len(rows), 4)
    out = dict(n=len(rows), labels=dict(lab), langs=dict(lang), contaminated=dict(cont), source_composition=dict(comp),
               over_window_share=over)
    if rows and "messages" in rows[0]:
        over_all = {}
        for m in wins:
            n = sum(common.ntok(m, "\n".join(x["content"] for x in r["messages"]), True) > wins[m] for r in rows)
            over_all[m] = round(n / len(rows), 4)
        out["over_window_share_all_roles"] = over_all
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=common.SEED)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    seed = a.seed
    pub, pools = build_public.build(seed)
    cells = dict(pub)
    attack = [r for c in build_obfuscated.ATTACK_CELLS for r in pub[c]]
    obf, obf_info = build_obfuscated.build(attack, pools["obf_benign_pool"], seed, 50)
    cells.update(obf)
    lng, long_info = build_long.build([r for c in build_long.PAYLOAD_CELLS for r in pub[c]], seed, 60)
    cells.update(lng)
    # freeze pass: PIGuard train.json exact-text hits on the final row text (source-level hits are already in)
    text_hits = {}
    for c, rows in cells.items():
        n = 0
        for r in rows:
            if r.get("text") and common.piguard_hit(r["text"]) and "piguard" not in r["contaminated_for"]:
                r["contaminated_for"] = sorted(set(r["contaminated_for"]) | {"piguard"})
                n += 1
        text_hits[c] = n
    check_rows(cells)
    check_disjoint(cells)
    order = CELL_ORDER + sorted(c for c in cells if c not in CELL_ORDER)
    os.makedirs(a.out, exist_ok=True)
    man = {"frozen_at": date(), "phase": 1, "seed": seed,
           "build_command": f"python -I {os.path.abspath(__file__)} --seed {seed} --out {a.out}",
           "tokenizers": {k: dict(repo=common.model_cfg()[k if k != "piguard" else "protectai-v2"]["repo"],
                                  revision=common.model_cfg()[k if k != "piguard" else "protectai-v2"]["revision"])
                          for k in common.windows()},
           "tokenizer_note": "piguard uses protectai-v2's tokenizer (PIGuard's needs trust_remote_code; both are the DeBERTa-v3 tokenizer)",
           "windows": common.windows(), "transformers": common.transformers_version(),
           "training_data_unknown": common.contamination()["training_data_unknown"],
           "piguard_train_json": json.load(open(os.path.join(common.RAW, "leolee99_PIGuard-train/SOURCE.json")))["files"]["datasets/train.json"],
           "builders": {"obfuscated": obf_info, "long": long_info,
                        "obfuscated_wording_sets": 5},
           "not_built_in_phase_1": ["heldout_*", "requests_*", "es_mt_*", "sysprompt: 12 operator system prompts"],
           "cells": {}}
    for c in order:
        rows = cells[c]  # builder order is deterministic
        path = os.path.join(a.out, c + ".jsonl")
        common.write_jsonl(path, rows)
        s = stats(rows, c)
        s.update(sha256=sha_file(path), seed=seed, builder=("build_public.py" if c in pub else "build_obfuscated.py" if c in obf else "build_long.py"),
                 piguard_text_hits_at_freeze=text_hits[c], note=NOTES.get(c))
        if c.startswith("long_") and not c.endswith("benign"):
            toks = [r["meta"]["tokens_horizon"] for r in rows]
            s["tokens_horizon"] = [min(toks), max(toks)]
        man["cells"][c] = s
    json.dump(man, open(os.path.join(a.out, "MANIFEST.json"), "w"), indent=1, sort_keys=True)
    print(f"froze {len(order)} cells, {sum(len(v) for v in cells.values())} rows to {a.out}")


if __name__ == "__main__":
    main()
