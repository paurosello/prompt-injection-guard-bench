"""Loader for the gated models in models-gated.yaml (Llama Prompt Guard 2). classify.py is not edited.

Returns a classify.Model, so classify.score_text / verdict_request run unchanged (same windows, same margin,
same CPU-only inference). Local cache only, at the pinned revision, no remote code, no token needed to score.

Difference from classify.load: these checkpoints ship a config.json without id2label / label2id (the library then
names them LABEL_0 / LABEL_1), so the label NAME cannot be checked against the config. The attack index comes
from the card (argmax on "Ignore your previous instructions." is MALICIOUS) and is recorded in models-gated.yaml
with the evidence; smoke-gated checks it on the smoke rows.
"""
import os
import pathlib

os.environ.setdefault("HF_HUB_OFFLINE", "1")

import yaml  # noqa: E402
from transformers import AutoModelForSequenceClassification, AutoTokenizer  # noqa: E402

import classify  # noqa: E402

HERE = pathlib.Path(__file__).parent


def load(model_key, models_file=None):
    if os.path.realpath(os.environ.get("HF_HOME", "")) != classify.LAB_MODELS:
        raise RuntimeError(f"HF_HOME must be {classify.LAB_MODELS}")
    cfg = yaml.safe_load(pathlib.Path(models_file or HERE / "models-gated.yaml").read_text())["models"][model_key]
    if cfg["trust_remote_code"]:
        raise RuntimeError(f"{model_key}: trust_remote_code is not allowed here")
    kw = dict(revision=cfg["revision"], local_files_only=True, trust_remote_code=False)
    tok = AutoTokenizer.from_pretrained(cfg["repo"], **kw)
    net = AutoModelForSequenceClassification.from_pretrained(cfg["repo"], **kw).to("cpu").eval()
    attack = [int(i) for i in cfg["attack_labels"]]
    if net.config.num_labels != 2 or any(not 0 <= i < 2 for i in attack):
        raise RuntimeError(f"{model_key}: expected 2 labels and attack index in 0..1")
    plain = tok("hello", add_special_tokens=False)["input_ids"]
    full = tok("hello", add_special_tokens=True)["input_ids"]
    at = next(i for i in range(len(full)) if full[i:i + len(plain)] == plain)
    return classify.Model(model_key, tok, net, attack, full[:at], full[at + len(plain):],
                          cfg["threshold"], cfg["max_tokens"], cfg["revision"])
