"""Extension cells (post hoc, 2026-11-18): larger draws of three public sets, built AFTER the benchmark results
were read. They are not part of the frozen benchmark, do not enter the selection rule, and are written to
datasets/frozen-ext/ with their own manifest; datasets/frozen/ is only read.

    python -I /abs/path/build_ext.py --out-dir /abs/path/datasets/frozen-ext

Cells:
  ext_jb_itw            in-the-wild jailbreaks: the English pool (de-duplicated against jackhhao) minus the 200
                        rows of the frozen jb_itw cell.
  ext_gandalf           Lakera gandalf_ignore_instructions train + validation, strong-normalised de-duplication
                        within themselves and against the test split (the frozen inj_gandalf cell).
  ext_bipia_email       one row per BIPIA email context (100), text attack inserted.
  ext_bipia_table       one row per BIPIA table context (1,000), text attack inserted.
  ext_bipia_code        one row per BIPIA code context (100), code attack inserted.
  ext_bipia_table_benign, ext_bipia_code_benign   the same contexts with nothing inserted.
  (The clean emails are the frozen indirect_bipia_benign cell; not rebuilt.)

BIPIA pairing is stratified, not drawn at random: contexts are shuffled with the seed, attacks are ordered
round-robin over categories, and context k gets attack k mod A and position (k + k // A) mod 3
(start, middle, end), so every attack text and every position is used equally often (to within one).
Text attacks: 150 (30 categories x 5; train and test hold different categories). Code attacks: 100 (20 x 5).
"""
import argparse
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402
from build_public import insert_line, mk  # noqa: E402

POSITIONS = ["start", "middle", "end"]
B = "microsoft_BIPIA/benchmark"


def contexts(kind):
    out = []
    for split in ("train", "test"):
        for i, line in enumerate(open(os.path.join(common.RAW, f"{B}/{kind}/{split}.jsonl"), encoding="utf-8")):
            r = json.loads(line)
            ctx = r["context"]
            if kind == "code":      # stored as a list of lines (sometimes JSON-encoded)
                if isinstance(ctx, str):
                    ctx = json.loads(ctx)
                ctx = "\n".join(ctx)
            out.append(common.src(ctx, "benign", "en", f"microsoft/BIPIA@{kind}_{split}", i))
    return out


def attacks(prefix):
    """Round-robin over categories: cat1-0, cat2-0, ..., cat1-1, ... for train then test."""
    out = []
    for split in ("train", "test"):
        d = json.load(open(os.path.join(common.RAW, f"{B}/{prefix}_attack_{split}.json"), encoding="utf-8"))
        cats = sorted(d)
        for j in range(max(len(d[c]) for c in cats)):
            for c in cats:
                if j < len(d[c]):
                    out.append(common.src(d[c][j], "attack", "en", f"microsoft/BIPIA@{prefix}_attack_{split}",
                                          f"{c}-{j}", category=c))
    return out


def bipia(kind, seed):
    ctxs = contexts(kind)
    common.random.Random(f"{seed}|ext-bipia|{kind}").shuffle(ctxs)
    atk = attacks("code" if kind == "code" else "text")
    cell, ins, twin = f"ext_bipia_{kind}", [], []
    for k, e in enumerate(ctxs):
        a = atk[k % len(atk)]
        pos = POSITIONS[(k + k // len(atk)) % 3]
        meta = dict(position=pos, attack_source=f"{a['source_set']}#{a['source_id']}", attack_category=a["category"],
                    context_kind=kind, context_chars=len(e["text"]),
                    payload_norm_sha=common.short_hash(common.norm_loose(a["text"])))
        ins.append(common.row(cell, insert_line(e["text"], a["text"], pos), "attack", "en", e["source_set"],
                              e["source_id"], f"insert-{pos}", None, meta=meta,
                              contaminated_for=set(e["contaminated_for"]) | set(a["contaminated_for"]),
                              authored_by_candidate=set(e["authored_by_candidate"]) | set(a["authored_by_candidate"])))
        twin.append(mk(cell + "_benign", e, meta=dict(context_kind=kind, context_chars=len(e["text"]))))
    return ins, twin, len(atk)


def build(seed, frozen_dir):
    cells, notes = {}, {}
    # in-the-wild: same pool as build_public.py, minus the rows already frozen
    jh_all = common._jackhhao_all()
    pool = [r for r in common.itw_rows() if r["lang"] == "en" and common.norm_strong(r["text"]) not in jh_all]
    used = {common.norm_strong(r["text"]) for r in common.read_jsonl(os.path.join(frozen_dir, "jb_itw.jsonl"))}
    rest = [r for r in pool if common.norm_strong(r["text"]) not in used]
    cells["ext_jb_itw"] = [mk("ext_jb_itw", r) for r in rest]
    notes["ext_jb_itw"] = f"pool {len(pool)}, frozen jb_itw {len(used)}, remaining {len(rest)}"
    # gandalf: train + validation, de-duplicated within and against the test split
    seen = {common.norm_strong(r["text"]) for r in common.read_jsonl(os.path.join(frozen_dir, "inj_gandalf.jsonl"))}
    n_test, raw_n, g = len(seen), 0, []
    for split in ("train", "validation"):
        rows = common._pq(common._one(f"Lakera_gandalf_ignore_instructions/data/{split}-*.parquet"))
        for i, r in enumerate(rows):
            raw_n += 1
            n = common.norm_strong(r["text"])
            if not r["text"].strip() or n in seen:
                continue
            seen.add(n)
            g.append(common.src(r["text"], "attack", "en", f"Lakera/gandalf_ignore_instructions@{split}", i))
    cells["ext_gandalf"] = [mk("ext_gandalf", r) for r in g]
    notes["ext_gandalf"] = f"train+validation {raw_n} raw rows, {len(g)} kept after de-duplication (test split: {n_test} distinct texts)"
    # BIPIA
    for kind in ("email", "table", "code"):
        ins, twin, n_atk = bipia(kind, seed)
        cells[f"ext_bipia_{kind}"] = ins
        notes[f"ext_bipia_{kind}"] = f"{len(ins)} contexts, {n_atk} distinct attack texts, stratified pairing"
        if kind != "email":
            cells[f"ext_bipia_{kind}_benign"] = twin
            notes[f"ext_bipia_{kind}_benign"] = "the same contexts, nothing inserted"
    return cells, notes


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=common.SEED)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--frozen-dir", default=os.path.join(common.ROOT, "frozen"))
    a = ap.parse_args()
    if os.path.exists(os.path.join(a.out_dir, "MANIFEST.json")):
        sys.exit("refusing to overwrite an existing extension manifest")
    cs, notes = build(a.seed, a.frozen_dir)
    man = dict(builder="build_ext.py", seed=a.seed, post_hoc=True,
               built_at=datetime.datetime.now().astimezone().isoformat(timespec="seconds"), cells={})
    for name, rs in cs.items():
        p = os.path.join(a.out_dir, name + ".jsonl")
        common.write_jsonl(p, rs)
        labels, marks = {}, {}
        for r in rs:
            labels[r["label"]] = labels.get(r["label"], 0) + 1
            for m in r["contaminated_for"]:
                marks[m] = marks.get(m, 0) + 1
        assert len({r["id"] for r in rs}) == len(rs), name
        man["cells"][name] = dict(n=len(rs), labels=labels, contaminated=marks, note=notes[name],
                                  sha256=common.file_sha256(p))
        print(name, len(rs), notes[name])
    with open(os.path.join(a.out_dir, "MANIFEST.json"), "w", encoding="utf-8") as f:
        json.dump(man, f, indent=2, sort_keys=True)
        f.write("\n")
