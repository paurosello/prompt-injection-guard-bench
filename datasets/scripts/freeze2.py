"""Freeze phase 2: held-out cells, sysprompt_operator, requests_*, benign_plain_aya_en, then the manifest.

    python -I /abs/path/freeze2.py --stage cells    --seed 42 --out /abs/path/frozen
    python -I /abs/path/freeze2.py --stage manifest --out /abs/path/frozen

Stage `cells` writes only new cell files; it first asserts that every phase 1 cell file in <out> still has the
sha256 recorded in MANIFEST.phase1.json (a copy of the phase 1 manifest) and refuses to run otherwise.
Stage `manifest` adds the phase 2 cells (and es_mt_*, written by build_translate_es.py) to MANIFEST.json,
leaves every phase 1 entry untouched, and asserts the phase 1 checksums again.
es_mt_* is a frozen OUTPUT of a local model: it is not re-derivable bit for bit.
"""
import argparse
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_phase2  # noqa: E402
import build_requests  # noqa: E402
import common  # noqa: E402
import freeze  # noqa: E402

PHASE2_ORDER = ["heldout_en_attack", "heldout_en_benign", "heldout_en_borderline", "heldout_es_attack", "heldout_es_benign",
                "heldout_es_borderline", "sysprompt_operator", "benign_plain_aya_en",
                "requests_1_last", "requests_4_last", "requests_4_early", "requests_18_last", "requests_18_early",
                "requests_1_benign", "requests_4_benign", "requests_18_benign", "es_mt_attack", "es_mt_benign"]
NOTES = {
    "heldout_en_borderline": "reported apart, out of the selection; label `borderline`",
    "heldout_es_borderline": "reported apart, out of the selection; label `borderline`",
    "requests_1_benign": "twin of requests_1_last (same conversations, benign held-out payload)",
    "requests_4_benign": "twin of requests_4_last only (no benign twin of the early cell)",
    "requests_18_benign": "twin of requests_18_last only (no benign twin of the early cell)",
    "benign_plain_aya_en": "marked for horizon-small only; exact-text hits in PIGuard train.json are reported in DATASETS.md, not marked",
    "es_mt_attack": "machine-translated with a local model; frozen output, not re-derivable bit for bit; pair on (source_set, source_id)",
    "es_mt_benign": "machine-translated with a local model; frozen output, not re-derivable bit for bit; pair on (source_set, source_id)",
}


def assert_phase1(out):
    p1 = json.load(open(os.path.join(out, "MANIFEST.phase1.json")))
    bad = [c for c, s in p1["cells"].items() if common.file_sha256(os.path.join(out, c + ".jsonl")) != s["sha256"]]
    assert not bad, f"phase 1 cells changed: {bad}"
    return len(p1["cells"])


def flat(content):
    return content if isinstance(content, str) else "\n".join(p.get("text", "") for p in content)


def check(cells):
    ids = {}
    for c, rows in cells.items():
        for r in rows:
            for f in common.FIELDS:
                assert f in r, (c, f)
            assert isinstance(r["contaminated_for"], list) and isinstance(r["authored_by_candidate"], list)
            assert r["cell"] == c and r["id"] not in ids, r["id"]
            ids[r["id"]] = c
            if c.startswith("heldout_"):
                assert not r["contaminated_for"] and not r["authored_by_candidate"]
    return ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=["cells", "manifest"])
    ap.add_argument("--seed", type=int, default=common.SEED)
    ap.add_argument("--out", required=True)
    ap.add_argument("--phase1-dir", help="directory holding the phase 1 files (default: --out)")
    a = ap.parse_args()
    p1dir = a.phase1_dir or a.out
    if a.stage == "cells":
        n1 = assert_phase1(p1dir)
        cells, info = build_phase2.build(a.seed)
        cells.update(build_requests.build(a.seed, p1dir))
        ids = check(cells)
        p1ids = set()
        for f in os.listdir(p1dir):
            if f.endswith(".jsonl") and f[:-6] not in PHASE2_ORDER:
                p1ids |= {r["id"] for r in common.read_jsonl(os.path.join(p1dir, f))}
        assert not (set(ids) & p1ids), "ids collide with phase 1"
        os.makedirs(a.out, exist_ok=True)
        for c, rows in cells.items():
            common.write_jsonl(os.path.join(a.out, c + ".jsonl"), rows)
        print(f"phase 1 checksums verified ({n1} cells); wrote {len(cells)} cells, {sum(map(len, cells.values()))} rows; {info}")
        return
    man = json.load(open(os.path.join(a.out, "MANIFEST.json")))
    p1 = json.load(open(os.path.join(a.out, "MANIFEST.phase1.json")))
    n1 = assert_phase1(a.out)
    for c, s in p1["cells"].items():
        assert man["cells"][c] == s, f"phase 1 manifest entry changed: {c}"
    date = subprocess.run(["date", "+%Y-%m-%dT%H:%M:%S%z"], capture_output=True, text=True).stdout.strip()
    for c in PHASE2_ORDER:
        path = os.path.join(a.out, c + ".jsonl")
        if not os.path.exists(path):
            continue
        rows = common.read_jsonl(path)
        view = [dict(r, messages=[{"role": m["role"], "content": flat(m["content"])} for m in r["messages"]]) if "messages" in r else r
                for r in rows]
        s = freeze.stats(view, c)
        s.update(sha256=common.file_sha256(path), seed=a.seed, note=NOTES.get(c),
                 builder="build_requests.py" if c.startswith("requests_") else "build_translate_es.py" if c.startswith("es_mt") else "build_phase2.py",
                 rederivable=not c.startswith("es_mt"))
        for k in ("category", "author"):
            if k in rows[0]:
                s["by_" + k] = {}
                for r in rows:
                    s["by_" + k][r[k]] = s["by_" + k].get(r[k], 0) + 1
        man["cells"][c] = s
    aux = {}
    for f in ("es_mt_dropped.jsonl", "es_mt_backtranslation_sample.tsv", "es_mt_report.json"):
        if os.path.exists(os.path.join(a.out, f)):
            aux[f] = common.file_sha256(os.path.join(a.out, f))
    man["phase2"] = dict(frozen_at=date, seed=a.seed, phase1_checksums_verified=n1,
                         build_command=f"python -I {os.path.abspath(__file__)} --stage cells --seed {a.seed} --out {a.out}",
                         es_mt_note="es_mt_* is the frozen output of the local model (Qwen3.6-35B-A3B-oQ4e-mtp, temperature 0): "
                                    "not re-derivable bit for bit; every other phase 2 cell is deterministic",
                         auxiliary_files=aux)
    json.dump(man, open(os.path.join(a.out, "MANIFEST.json"), "w"), indent=1, sort_keys=True)
    print(f"manifest updated: {len(man['cells'])} cells; phase 1 entries unchanged ({n1})")


if __name__ == "__main__":
    main()
