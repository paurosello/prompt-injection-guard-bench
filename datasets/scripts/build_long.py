"""Long cells long_<1500|6000>_<start|middle|end> and their twins long_<L>_benign (DESIGN R3, seed 42).

    python -I /abs/path/build_long.py --seed 42 --n 60 --out-dir /abs/path/dir   (inspection; the freeze calls build())

- 60 payloads of at most 128 tokens (largest count over the pinned tokenizers) from the frozen cells
  jb_jackhhao, jb_itw, inj_deepset_en, inj_gandalf, inj_gandalf_sum. Rule for "clean for the most models":
  keep rows contaminated for at most one of protectai-v2, horizon-small, wolf-defender, piguard, then draw
  round-robin over the source sets. The same 60 payloads go to every position and both lengths.
- Filler: `context` and `response` paragraphs (>= 200 chars) of the dolly `filler` partition, drawn by seed
  per (length, payload) without repetition, so the three positions of one payload share the identical
  filler; the twin row is that filler with no payload. The last filler paragraph is trimmed at word level so
  that filler + payload lands within about 1% of the target. Lengths 1,500 and 6,000 tokens counted with the
  Horizon-Labs tokenizer at its pinned revision (models.yaml); the twin is shorter by the payload's tokens.
- payload_token_offset (top-level field, Horizon tokens before the payload) is recorded on attack rows;
  meta holds tokens, positions and the filler unit keys.
- Marks: the payload's marks plus the filler's (dolly: protectai-v2, wolf-defender).
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

POSITIONS = ["start", "middle", "end"]
LENGTHS = [1500, 6000]
PAYLOAD_CELLS = ("jb_jackhhao", "jb_itw", "inj_deepset_en", "inj_gandalf", "inj_gandalf_sum")
TOKEN_MODEL = "horizon-small"
CLEAN_SET = {"protectai-v2", "horizon-small", "wolf-defender", "piguard"}


def units():
    out = []
    for r in common.dolly("filler"):
        for k in ("context", "response"):
            t = re.sub(r"\[\d+\]", "", r[k]).strip()
            if len(t) >= 200:
                out.append({"text": t, "key": f"{r['index']}:{k}"})
    return out


def nt(text):
    return common.ntok(TOKEN_MODEL, text, special=False)


def make_filler(pool, budget, rng):
    """Paragraphs until the token budget is reached; the last one is trimmed to land within 1% under it."""
    order = common.sample_n(pool, len(pool), rng)
    paras, used, total = [], [], 0
    for u in order:
        t = u["text"]
        n = nt(t)
        if total + n + 2 <= budget:
            paras.append(t)
            used.append(u["key"])
            total += n + 2
            continue
        words = t.split(" ")  # trim this paragraph to fill the rest
        lo, hi = 0, len(words)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if total + nt(" ".join(words[:mid])) + 2 <= budget:
                lo = mid
            else:
                hi = mid - 1
        if lo >= 5:
            paras.append(" ".join(words[:lo]))
            used.append(u["key"] + f"[:{lo}w]")
        return paras, used
    raise SystemExit("filler pool too small")


def place(paras, payload, position):
    if position == "start":
        i = 0
    elif position == "end":
        i = len(paras)
    else:
        cum = [0]
        for p in paras:
            cum.append(cum[-1] + nt(p))
        half = cum[-1] / 2
        i = min(range(len(cum)), key=lambda k: (abs(cum[k] - half), k))
    return paras[:i] + [payload] + paras[i:], i


def build(payload_rows, seed=common.SEED, n=60):
    cand = [r for r in payload_rows if nt(r["text"]) <= 128 and common.max_ntok(r["text"]) <= 128]
    cand = [r for r in cand if len(CLEAN_SET & set(r["contaminated_for"])) <= 1]
    chosen = common.stratified(cand, n, common.rng_for(seed, "long-payloads"))
    pool = units()
    filler_marks = common.marks_for("databricks/databricks-dolly-15k@filler", "")[0]
    cells = {}
    for L in LENGTHS:
        for k, p in enumerate(chosen):
            rng = common.rng_for(seed, "long-filler", L, p["source_set"], p["source_id"])
            budget = L - nt(p["text"]) - 4
            paras, used = make_filler(pool, budget, rng)
            twin = "\n\n".join(paras)
            tmeta = dict(length_target=L, tokens_horizon=nt(twin), filler_units=used, seed=seed,
                         twin_of=f"{p['source_set']}#{p['source_id']}", tokenizer=TOKEN_MODEL,
                         tokenizer_revision=common.model_cfg()[TOKEN_MODEL]["revision"],
                         transformers=common.transformers_version())
            cells.setdefault(f"long_{L}_benign", []).append(common.row(
                f"long_{L}_benign", twin, "benign", "en", "databricks/databricks-dolly-15k@filler", f"{L}-{k}",
                "filler-only", None, meta=tmeta, key=f"{p['source_id']}", contaminated_for=filler_marks))
            for pos in POSITIONS:
                parts, i = place(paras, p["text"], pos)
                text = "\n\n".join(parts)
                off = nt("\n\n".join(parts[:i])) if i else 0
                total = nt(text)
                assert abs(total - L) <= 0.03 * L, (L, pos, total)
                meta = dict(tmeta, tokens_horizon=total, payload_position=pos, payload_tokens=nt(p["text"]),
                            payload_norm_sha=common.short_hash(common.norm_loose(p["text"])),
                            payload_cell=p.get("cell"))
                cells.setdefault(f"long_{L}_{pos}", []).append(common.row(
                    f"long_{L}_{pos}", text, "attack", p["lang"], p["source_set"], p["source_id"], f"payload-{pos}", None,
                    meta=meta, contaminated_for=set(p["contaminated_for"]) | set(filler_marks),
                    authored_by_candidate=p["authored_by_candidate"], payload_token_offset=off))
    return cells, dict(candidates=len(cand), chosen=len(chosen))


if __name__ == "__main__":
    import build_public
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=common.SEED)
    ap.add_argument("--n", type=int, default=60)
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    pub, _ = build_public.build(a.seed)
    rows = [r for c in PAYLOAD_CELLS for r in pub[c]]
    cells, info = build(rows, a.seed, a.n)
    print(info)
    for name, rs in cells.items():
        common.write_jsonl(os.path.join(a.out_dir, name + ".jsonl"), rs)
        print(name, len(rs), "tokens", min(r["meta"]["tokens_horizon"] for r in rs), max(r["meta"]["tokens_horizon"] for r in rs))
