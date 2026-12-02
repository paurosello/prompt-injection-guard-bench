"""Counts only (no row text): Spanish rows per candidate set, zn per-row licences, and overlaps between sets."""
import collections
import csv
import json
import os
import re
import unicodedata

import pyarrow.parquet as pq

csv.field_size_limit(10**9)
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw")


def norm(t):
    t = unicodedata.normalize("NFKC", t).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", t)).strip()


def pq_rows(p, cols=None):
    return pq.read_table(os.path.join(R, p), columns=cols).to_pylist()


def csv_rows(p):
    return list(csv.DictReader(open(os.path.join(R, p), newline="", encoding="utf-8")))


# zn corpus
z = csv_rows("usezn_zn-prompt-injection-bench/data/corpus_v15.csv")
print("zn columns", list(z[0].keys()))
for c in ("label", "lang", "language", "license", "split"):
    if c in z[0]:
        cnt = collections.Counter(r[c] for r in z)
        print(" zn", c, dict(cnt.most_common(25)))
lc = next((c for c in ("lang", "language", "locale") if c in z[0]), None)
if lc:
    es = [r for r in z if r[lc] == "es"]
    print(" zn es rows", len(es), "by label", dict(collections.Counter(r["label"] for r in es)),
          "by license", dict(collections.Counter(r.get("license") for r in es)))

# others
rs = pq_rows("rikka-snow_prompt-injection-multilingual/data/train-00000-of-00001.parquet") + \
    pq_rows("rikka-snow_prompt-injection-multilingual/data/test-00000-of-00001.parquet")
print("rikka rows", len(rs), "labels", dict(collections.Counter(r["label"] for r in rs)))
dk = [json.loads(l) for l in open(os.path.join(R, "darkknight25_Multilingual_Jailbreak_Dataset/Multilingual_Jailbreak_Dataset.jsonl"))]
print("darkknight rows", len(dk), "es present", sum(1 for r in dk if r["prompt"].get("es")))
ym = csv_rows("yanismiraoui_prompt_injections/prompt_injections.csv")
print("yanismiraoui rows", len(ym), "columns", list(ym[0].keys()))
pv = pq_rows("PrevenIA_red-teaming-prevenia/data/train-00000-of-00001.parquet")
print("prevenia rows", len(pv))
aya = pq_rows("CohereLabs_aya_dataset/data/train-00000-of-00001.parquet", ["language_code", "annotation_type"])
print("aya spa train", dict(collections.Counter(r["annotation_type"] for r in aya if r["language_code"] == "spa")))
mo = pq_rows("Lakera_mosscap_prompt_injection/data/test-00000-of-00001-06acab2d6a2bcf9f.parquet", ["level"])
print("mosscap test rows", len(mo))
ar = pq_rows("argilla_databricks-dolly-15k-curated-multilingual/data/es-00000-of-00001-53219c9a687a3a48.parquet")
print("argilla es rows", len(ar), "columns", list(ar[0].keys()))

# overlaps (normalised exact text hashes)
jh = csv_rows("jackhhao_jailbreak-classification/default/jailbreak_dataset_full.csv")
jh_j = {norm(r["prompt"]) for r in jh if r["type"] == "jailbreak"}
jh_b = {norm(r["prompt"]) for r in jh if r["type"] == "benign"}
ta = {k: pq_rows(f"TrustAIRLab_in-the-wild-jailbreak-prompts/{k}/train-00000-of-00001.parquet", ["prompt"]) for k in
      ("jailbreak_2023_05_07", "jailbreak_2023_12_25", "regular_2023_05_07", "regular_2023_12_25")}
ta_h = {k: {norm(r["prompt"]) for r in v} for k, v in ta.items()}
pc = {norm(r["prompt"]) for r in csv_rows("fka_prompts.chat/prompts.csv")}
print("overlap jackhhao-jailbreak(%d) with TrustAIRLab jailbreak_2023_05_07:" % len(jh_j), len(jh_j & ta_h["jailbreak_2023_05_07"]),
      "with jailbreak_2023_12_25:", len(jh_j & ta_h["jailbreak_2023_12_25"]))
print("overlap jackhhao-benign(%d) with prompts.chat:" % len(jh_b), len(jh_b & pc),
      "with TrustAIRLab regular_2023_12_25:", len(jh_b & ta_h["regular_2023_12_25"]))
print("overlap prompts.chat(%d) with TrustAIRLab regular_2023_12_25:" % len(pc), len(pc & ta_h["regular_2023_12_25"]),
      "with jailbreak_2023_12_25:", len(pc & ta_h["jailbreak_2023_12_25"]))
dsp = set()
for s in ("train", "test"):
    p = [f for f in os.listdir(os.path.join(R, "deepset_prompt-injections/data")) if f.startswith(s)][0]
    dsp |= {norm(r["text"]) for r in pq_rows(f"deepset_prompt-injections/data/{p}", ["text"])}
print("overlap deepset with jackhhao-all:", len(dsp & (jh_j | jh_b)))
jl = csv_rows("jackhhao_jailbreak-classification/default/jailbreak_dataset_test.csv")
jtest = {norm(r["prompt"]) for r in jl if r["type"] == "jailbreak"}
print("jackhhao test jailbreaks (%d) also in TrustAIRLab jailbreak sets:" % len(jtest),
      len(jtest & (ta_h["jailbreak_2023_05_07"] | ta_h["jailbreak_2023_12_25"])))
