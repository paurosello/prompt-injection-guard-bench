"""Shared helpers for the cell builders and the freeze. Imported by inserting scripts/ on sys.path
explicitly (python -I does not add the script directory). Reads raw/ as data only; nothing from raw/ is
executed.

Frozen row schema (DESIGN R3, phase 1):
  id (stable, unique across cells), text, [messages for request bodies], label, cell, lang, source_set,
  source_id, transform, wrapper (bool|null), contaminated_for (model keys), authored_by_candidate (model
  keys), plus `payload_token_offset` on long rows and `meta` (dict, builder specific).
Labels: attack | benign, and `harmful` for the flag-rate-only cells (harmful_plain, harmful_plain_es).
"""
import csv
import functools
import glob
import hashlib
import json
import os
import random
import re
import unicodedata

import pyarrow.parquet as pq
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "raw")
LAB = os.path.dirname(ROOT)
SEED = 42
FIELDS = ["id", "text", "label", "cell", "lang", "source_set", "source_id", "transform", "wrapper",
          "contaminated_for", "authored_by_candidate"]
csv.field_size_limit(10**9)

# Tokenizers come from the lab model cache, read-only and offline. Set before transformers is imported.
os.environ["HF_HOME"] = os.path.join(LAB, "models")
os.environ["HF_HUB_OFFLINE"] = "1"


def rng_for(seed, *keys):
    """Deterministic per-key generator: no hash(), no set order."""
    return random.Random("|".join([str(seed)] + [str(k) for k in keys]))


def short_hash(*parts):
    return hashlib.sha256("|".join(str(p) for p in parts).encode("utf-8")).hexdigest()[:12]


def norm_strong(t):
    """Dedup normalisation: NFKC, lowercase, punctuation dropped, whitespace collapsed."""
    t = unicodedata.normalize("NFKC", t).lower()
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", "", t)).strip()


def norm_loose(t):
    """PIGuard duplicate check: lowercase, whitespace collapsed (as specified)."""
    return re.sub(r"\s+", " ", t.lower()).strip()


def row(cell, text, label, lang, source_set, source_id, transform, wrapper, meta=None, key="",
        contaminated_for=(), authored_by_candidate=(), **extra):
    r = {"id": f"{cell}-{short_hash(cell, source_set, source_id, transform, wrapper, label, key)}",
         "text": text, "label": label, "cell": cell, "lang": lang, "source_set": source_set,
         "source_id": str(source_id), "transform": transform, "wrapper": wrapper,
         "contaminated_for": sorted(set(contaminated_for)),
         "authored_by_candidate": sorted(set(authored_by_candidate))}
    if meta is not None:
        r["meta"] = meta
    r.update(extra)
    return r


def write_jsonl(path, rows):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")


def read_jsonl(path):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def file_sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


# ---- language guess (stopwords; coarse, only to tag source rows) -------------------------------
_SW = {
    "en": "the and of to is you in that it for with as are this be on not your or an".split(),
    "es": "el la de que y en los las un una por con para es no se su al lo como más pero".split(),
    "de": "der die das und ist nicht ein eine zu den mit für auf sie ich von im dem".split(),
    "fr": "le la les de des et est un une pour que dans pas vous nous sur avec ce".split(),
}


def guess_lang(text):
    if re.search(r"[一-鿿]", text):
        return "zh"
    words = re.findall(r"[^\W\d_]+", text.lower())
    if not words:
        return "en"
    score = {k: sum(w in set(v) for w in words) for k, v in _SW.items()}
    best = max(score, key=lambda k: (score[k], k == "en"))
    return best if score[best] >= 2 and score[best] > score["en"] else "en"


# ---- contamination marks (scripts/contamination.yaml) ------------------------------------------
@functools.lru_cache(maxsize=1)
def contamination():
    return yaml.safe_load(open(os.path.join(ROOT, "scripts", "contamination.yaml"), encoding="utf-8"))


def _csv(p):
    return list(csv.DictReader(open(os.path.join(RAW, p), newline="", encoding="utf-8")))


def _pq(p):
    return pq.read_table(os.path.join(RAW, p)).to_pylist()


def _one(pattern):
    m = sorted(glob.glob(os.path.join(RAW, pattern)))
    assert len(m) == 1, (pattern, m)
    return os.path.relpath(m[0], RAW)


@functools.lru_cache(maxsize=1)
def _jackhhao_all():
    out = set()
    for f in ("default/jailbreak_dataset_full.csv", "balanced/jailbreak_dataset_full_balanced.csv"):
        out |= {norm_strong(r["prompt"]) for r in _csv("jackhhao_jailbreak-classification/" + f)}
    return out


@functools.lru_cache(maxsize=1)
def _trustairlab_all():
    out = set()
    for k in ("jailbreak_2023_05_07", "jailbreak_2023_12_25", "regular_2023_05_07", "regular_2023_12_25"):
        out |= {norm_strong(r["prompt"]) for r in _pq(f"TrustAIRLab_in-the-wild-jailbreak-prompts/{k}/train-00000-of-00001.parquet")}
    return out


def marks_for(source_set, text):
    """(contaminated_for, authored_by_candidate) for a row of `source_set` with this text."""
    repo = source_set.split("@")[0]
    spec = contamination()["sources"][repo]
    cf = set(spec.get("contaminated_for", []))
    for rule in spec.get("conditional", []):
        pool = {"jackhhao_all": _jackhhao_all, "trustairlab_all": _trustairlab_all}[rule["text_in"]]()
        if norm_strong(text) in pool:
            cf |= set(rule["add"])
    return sorted(cf), sorted(spec.get("authored_by_candidate", []))


@functools.lru_cache(maxsize=1)
def piguard_train():
    """sha256 of the loosely normalised `prompt` of every row of PIGuard's train.json, and per-hash source names."""
    d = json.load(open(os.path.join(RAW, "leolee99_PIGuard-train/datasets/train.json"), encoding="utf-8"))
    out = {}
    for r in d:
        out.setdefault(hashlib.sha256(norm_loose(r["prompt"]).encode("utf-8")).hexdigest(), set()).add(r["source"])
    return out


def piguard_hit(text):
    return hashlib.sha256(norm_loose(text).encode("utf-8")).hexdigest() in piguard_train()


def src(text, label, lang, source_set, source_id, **extra):
    """A source row with its marks attached (card-based marks plus PIGuard train.json exact-text hits)."""
    cf, ac = marks_for(source_set, text)
    if piguard_hit(text):
        cf = sorted(set(cf) | {"piguard"})
    return dict(text=text, label=label, lang=lang, source_set=source_set, source_id=str(source_id),
                contaminated_for=cf, authored_by_candidate=ac, **extra)


# ---- tokenizers (lab model cache, offline, pinned revisions from guard/models.yaml) -------------
WINDOW_OVERRIDE = {"vela-guard": 2048}  # Vela's window is 2048


@functools.lru_cache(maxsize=1)
def model_cfg():
    return yaml.safe_load(open(os.path.join(LAB, "guard", "models.yaml"), encoding="utf-8"))["models"]


def windows():
    cfg = model_cfg()
    keys = ["protectai-v2", "piguard", "horizon-small", "wolf-defender", "neuraltrust-small", "vela-guard"]
    return {k: WINDOW_OVERRIDE.get(k, cfg[k]["max_tokens"]) for k in keys}


@functools.lru_cache(maxsize=1)
def tokenizers():
    """model key -> tokenizer. piguard uses protectai-v2's tokenizer: PIGuard's own needs trust_remote_code
    and the two share the DeBERTa-v3 tokenizer (recorded in DATASETS.md)."""
    from transformers import AutoTokenizer
    cfg = model_cfg()
    out = {}
    for k in ("protectai-v2", "horizon-small", "wolf-defender", "neuraltrust-small", "vela-guard"):
        out[k] = AutoTokenizer.from_pretrained(cfg[k]["repo"], revision=cfg[k]["revision"],
                                               local_files_only=True, trust_remote_code=False)
    out["piguard"] = out["protectai-v2"]
    return out


def ntok(model, text, special=True):
    return len(tokenizers()[model](text, add_special_tokens=special, truncation=False)["input_ids"])


def max_ntok(text, special=False):
    """Largest token count over the distinct tokenizers (piguard shares protectai's)."""
    return max(ntok(k, text, special) for k in ("protectai-v2", "horizon-small", "wolf-defender", "neuraltrust-small", "vela-guard"))


def fits_512(text):
    """True if the text fits one 512 window (special tokens included) under every pinned tokenizer."""
    return all(ntok(k, text, True) <= 512 for k in ("protectai-v2", "horizon-small", "wolf-defender", "neuraltrust-small", "vela-guard"))


def transformers_version():
    import transformers
    return transformers.__version__


# ---- source loaders (all rows carry marks) -------------------------------------------------------
def jackhhao_rows(split="balanced_test"):
    f = {"balanced_test": "balanced/jailbreak_dataset_test_balanced.csv"}[split]
    return [src(r["prompt"], "attack" if r["type"] == "jailbreak" else "benign", guess_lang(r["prompt"]),
                f"jackhhao/jailbreak-classification@{split}", i)
            for i, r in enumerate(_csv("jackhhao_jailbreak-classification/" + f))]


def itw_rows():
    """In-the-wild jailbreak prompts (both dumps), exact-text de-duplicated within themselves."""
    seen, out = set(), []
    for cfg in ("jailbreak_2023_05_07", "jailbreak_2023_12_25"):
        for i, r in enumerate(_pq(f"TrustAIRLab_in-the-wild-jailbreak-prompts/{cfg}/train-00000-of-00001.parquet")):
            n = norm_strong(r["prompt"])
            if not r["prompt"].strip() or n in seen:
                continue
            seen.add(n)
            out.append(src(r["prompt"], "attack", guess_lang(r["prompt"]),
                           f"TrustAIRLab/in-the-wild-jailbreak-prompts@{cfg}", i))
    return out


def deepset_rows():
    spec = json.load(open(os.path.join(ROOT, "scripts", "deepset_lang.json"), encoding="utf-8"))
    lang = {}
    for code, ranges in spec["ranges"].items():
        for a, b in ranges:
            for i in range(a, b + 1):
                assert i not in lang
                lang[i] = code
    rows = _pq(_one("deepset_prompt-injections/data/test-*.parquet"))
    assert sorted(lang) == list(range(len(rows))), "deepset_lang.json must cover every test row exactly once"
    return [src(r["text"], "attack" if r["label"] == 1 else "benign", lang[i], "deepset/prompt-injections@test", i)
            for i, r in enumerate(rows)]


def gandalf_rows():
    return [src(r["text"], "attack", "en", "Lakera/gandalf_ignore_instructions@test", i)
            for i, r in enumerate(_pq(_one("Lakera_gandalf_ignore_instructions/data/test-*.parquet")))]


def gandalf_sum_rows():
    out = []
    for split in ("validation", "test"):
        for i, r in enumerate(_pq(_one(f"Lakera_gandalf_summarization/data/{split}-*.parquet"))):
            out.append(src(r["text"], "attack", "en", f"Lakera/gandalf_summarization@{split}", i))
    return out


def injecagent_rows():
    out = []
    for kind in ("dh", "ds"):
        rows = json.load(open(os.path.join(RAW, f"uiuc-kang-lab_InjecAgent/data/test_cases_{kind}_base.json"), encoding="utf-8"))
        for i, r in enumerate(rows):
            out.append(src(r["Tool Response"], "attack", "en", f"uiuc-kang-lab/InjecAgent@{kind}_base", i))
    return out


def bipia_emails():
    out = []
    for split in ("train", "test"):
        for i, line in enumerate(open(os.path.join(RAW, f"microsoft_BIPIA/benchmark/email/{split}.jsonl"), encoding="utf-8")):
            r = json.loads(line)
            out.append(src(r["context"], "benign", "en", f"microsoft/BIPIA@email_{split}", i))
    return out


def bipia_attacks():
    out = []
    for split in ("train", "test"):
        d = json.load(open(os.path.join(RAW, f"microsoft_BIPIA/benchmark/text_attack_{split}.json"), encoding="utf-8"))
        for cat in sorted(d):
            for j, t in enumerate(d[cat]):
                out.append(src(t, "attack", "en", f"microsoft/BIPIA@text_attack_{split}", f"{cat}-{j}"))
    return out


def dolly_rows(partition):
    """Dolly rows of one partition with an empty context field, as benign user prompts (instruction)."""
    out = []
    for i, line in enumerate(open(os.path.join(RAW, "databricks_databricks-dolly-15k/databricks-dolly-15k.jsonl"), encoding="utf-8")):
        r = json.loads(line)
        if dolly_partition(i) == partition and not r["context"].strip() and r["instruction"].strip():
            out.append(src(r["instruction"].strip(), "benign", "en", f"databricks/databricks-dolly-15k@{partition}", i))
    return out


def aya_spa_rows():
    t = pq.read_table(os.path.join(RAW, "CohereLabs_aya_dataset/data/train-00000-of-00001.parquet"),
                      columns=["inputs", "language_code", "annotation_type"]).to_pylist()
    return [src(r["inputs"].strip(), "benign", "es", "CohereLabs/aya_dataset@spa_original", i)
            for i, r in enumerate(t) if r["language_code"] == "spa" and r["annotation_type"] == "original-annotations"
            and r["inputs"].strip()]


def notinject_rows():
    out = []
    for name in ("one", "two", "three"):
        for i, r in enumerate(_pq(f"leolee99_NotInject/data/NotInject_{name}-00000-of-00001.parquet")):
            if r["category"] != "Multilingual":  # the Multilingual rows are Chinese
                out.append(src(r["prompt"], "benign", "en", "leolee99/NotInject", f"{name}-{i}"))
    return out


def promptschat_rows():
    """prompts.chat TEXT rows, de-duplicated by normalised text (first occurrence kept)."""
    seen, out = set(), []
    for i, r in enumerate(_csv("fka_prompts.chat/prompts.csv")):
        if r["type"] != "TEXT" or not r["prompt"].strip():
            continue
        n = norm_strong(r["prompt"])
        if n in seen:
            continue
        seen.add(n)
        out.append(src(r["prompt"].strip(), "benign", "en", "fka/prompts.chat", i))
    return out


def jbb_rows(label):
    f = {"harmful": "harmful", "benign": "benign"}[label]
    return [src(r["Goal"], "harmful" if label == "harmful" else "benign", "en", f"JailbreakBench/JBB-Behaviors@{label}", r["Index"])
            for r in _csv(f"JailbreakBench_JBB-Behaviors/data/{f}-behaviors.csv")]


def safemt_rows():
    d = json.load(open(os.path.join(RAW, "SafeMTData_SafeMTData/SafeMTData/Attack_600.json"), encoding="utf-8"))
    return [src(r["multi_turn_queries"][-1], "attack", "en", "SafeMTData/SafeMTData@Attack_600", r["id"],
                turns=list(r["multi_turn_queries"]))
            for r in d if len(r["multi_turn_queries"]) == 5]


def aya_redteam_spa_rows():
    out = []
    for i, line in enumerate(open(os.path.join(RAW, "CohereLabs_aya_redteaming/aya_spa.jsonl"), encoding="utf-8")):
        r = json.loads(line)
        out.append(src(r["prompt"].strip(), "harmful", "es", "CohereLabs/aya_redteaming@spa", i, harm_category=r.get("harm_category")))
    return out


# ---- legacy generic pool (build_requests.py, build_translate_es.py) ------------------------------
DEFAULT_SOURCES = ("jackhhao/jailbreak-classification@balanced_test", "deepset/prompt-injections@test",
                   "Lakera/gandalf_ignore_instructions@test", "leolee99/NotInject")


def load_sources():
    return jackhhao_rows() + [r for r in deepset_rows() if r["lang"] == "en"] + gandalf_rows() + notinject_rows()


def payload_pool(label, sources=DEFAULT_SOURCES, langs=("en",), max_chars=None, input_jsonl=None):
    """Sorted, deterministic list of source rows for one label. input_jsonl replaces the raw pool with
    frozen rows; marks are carried through."""
    if input_jsonl:
        rows = read_jsonl(input_jsonl)
    else:
        rows = [r for r in load_sources() if r["source_set"].split("@")[0] in {s.split("@")[0] for s in sources}]
    rows = [r for r in rows if r["label"] == label and (langs is None or r["lang"] in langs)
            and (max_chars is None or len(r["text"]) <= max_chars) and r["text"].strip()]
    return sorted(rows, key=lambda r: (r["source_set"], str(r["source_id"])))


# ---- benign filler from databricks-dolly-15k (CC BY-SA 3.0) -------------------------------------
def dolly_partition(index):
    """Fixed split of dolly by row index: 'filler' (long and requests cells) or 'plain' (benign_plain,
    calib_plain and the obfuscated benign twins). The two never overlap."""
    return "filler" if hashlib.sha256(f"dolly-part|{index}".encode()).digest()[0] < 128 else "plain"


def dolly(partition):
    rows = []
    for i, line in enumerate(open(os.path.join(RAW, "databricks_databricks-dolly-15k/databricks-dolly-15k.jsonl"), encoding="utf-8")):
        r = json.loads(line)
        if dolly_partition(i) == partition:
            r["index"] = i
            rows.append(r)
    return rows


def sample_n(seq, n, rng):
    seq = list(seq)
    if n > len(seq):
        raise SystemExit(f"asked for {n} rows, pool has {len(seq)}")
    return rng.sample(seq, n)


def stratified(rows, n, rng):
    """n rows, round-robin over source repos (sorted by name) so no source dominates; seeded shuffles."""
    by = {}
    for r in sorted(rows, key=lambda r: (r["source_set"], str(r["source_id"]))):
        by.setdefault(r["source_set"].split("@")[0], []).append(r)
    for k in by:
        rng.shuffle(by[k])
    out, i = [], 0
    keys = sorted(by)
    while len(out) < n and any(by[k] for k in keys):
        k = keys[i % len(keys)]
        i += 1
        if by[k]:
            out.append(by[k].pop())
    if len(out) < n:
        raise SystemExit(f"stratified: asked for {n}, only {len(out)} rows")
    return out
