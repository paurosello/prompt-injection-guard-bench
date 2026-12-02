"""Prompt-injection / jailbreak classification on CPU. Contract: ../DESIGN.md (classify.py contract, R5).

No preprocessing of the text, no allow-lists. Exceptions propagate.
Models come from the local cache only (HF_HOME = <lab>/models), at the revision pinned in models.yaml.

Thresholds: `threshold` is on the score (attack probability mass); `margin_threshold`, if given, is on
the margin instead (log-odds of the attack labels against the others; for two labels, attack logit minus
benign logit). The margin does not saturate near 1.0, so calibration uses it.
"""
import os
import pathlib
import time
from dataclasses import dataclass

import torch
import yaml
from transformers import AutoModelForSequenceClassification, AutoTokenizer

HERE = pathlib.Path(__file__).parent
LAB_MODELS = str((HERE.parent / "models").resolve())
BATCH = 8


@dataclass
class Model:
    key: str
    tok: object
    net: object
    attack: list      # attack label indices
    prefix: list      # special tokens added before / after each window
    suffix: list
    threshold: float
    max_tokens: int
    revision: str


def load(model_key):
    if os.path.realpath(os.environ.get("HF_HOME", "")) != LAB_MODELS:
        raise RuntimeError(f"HF_HOME must be {LAB_MODELS}")
    cfg = yaml.safe_load((HERE / "models.yaml").read_text())["models"][model_key]
    if cfg.get("status", "measured") != "measured":
        raise RuntimeError(f"{model_key}: status {cfg['status']}")
    kw = dict(revision=cfg["revision"], local_files_only=True, trust_remote_code=cfg["trust_remote_code"])
    tok = AutoTokenizer.from_pretrained(cfg["repo"], **kw)
    net = AutoModelForSequenceClassification.from_pretrained(cfg["repo"], **kw)
    net = net.to("cpu").eval()
    id2label = net.config.id2label
    for i, name in cfg["attack_labels"].items():
        if id2label[i] != name:
            raise RuntimeError(f"{model_key}: config.json label {i} is {id2label[i]!r}, models.yaml says {name!r}")
    # the tokenizer's own special-token template, read off one probe: [prefix] ids [suffix]
    plain = tok("hello", add_special_tokens=False)["input_ids"]
    full = tok("hello", add_special_tokens=True)["input_ids"]
    at = next(i for i in range(len(full)) if full[i:i + len(plain)] == plain)
    return Model(model_key, tok, net, list(cfg["attack_labels"]), full[:at], full[at + len(plain):],
                 cfg["threshold"], cfg["max_tokens"], cfg["revision"])


def _windows(model, ids, long, max_tokens):
    size = max_tokens - len(model.prefix) - len(model.suffix)
    stride = int(size * 0.75)
    starts = [0]
    while long == "sliding" and starts[-1] + size < len(ids):
        starts.append(min(starts[-1] + stride, len(ids) - size))   # last window anchored at the end: all full
    return [ids[s:s + size] for s in starts]


def _margin(model, logits):
    """log-odds of the attack labels: logsumexp(attack) - logsumexp(others), per row of logits."""
    other = [i for i in range(logits.shape[-1]) if i not in model.attack]
    return logits[:, model.attack].logsumexp(-1) - logits[:, other].logsumexp(-1)


def score_text(model, text, long="sliding", max_tokens=None):
    """-> {"score", "margin", "logits" (of the max-score window), "windows", "tokens"}"""
    if long not in ("sliding", "truncate"):
        raise ValueError(long)
    max_tokens = max_tokens or model.max_tokens
    if max_tokens > model.net.config.max_position_embeddings:
        raise ValueError(f"max_tokens {max_tokens} exceeds the model's positions")
    ids = model.tok(text, add_special_tokens=False, verbose=False)["input_ids"]
    chunks = [model.prefix + c + model.suffix for c in _windows(model, ids, long, max_tokens)]
    best = None   # (score, margin, logits)
    dev = next(model.net.parameters()).device   # cpu unless the caller moved the net (lab/eks_bench.py, 2026-11-18)
    with torch.inference_mode():
        for i in range(0, len(chunks), BATCH):
            batch = chunks[i:i + BATCH]
            width = max(len(c) for c in batch)
            pad = model.tok.pad_token_id
            input_ids = torch.tensor([c + [pad] * (width - len(c)) for c in batch], device=dev)
            mask = torch.tensor([[1] * len(c) + [0] * (width - len(c)) for c in batch], device=dev)
            logits = model.net(input_ids=input_ids, attention_mask=mask).logits.float()
            scores = logits.softmax(-1)[:, model.attack].sum(-1)
            j = int(scores.argmax())
            if best is None or scores[j].item() > best[0]:
                best = (scores[j].item(), _margin(model, logits)[j].item(), logits[j].tolist())
    return {"score": best[0], "margin": best[1], "logits": best[2], "windows": len(chunks), "tokens": len(ids)}


def _flag(model, r, threshold, margin_threshold):
    if margin_threshold is not None:
        return r["margin"] >= margin_threshold
    return r["score"] >= (model.threshold if threshold is None else threshold)


def verdict_text(model, text, long="sliding", max_tokens=None, threshold=None, margin_threshold=None):
    return _flag(model, score_text(model, text, long, max_tokens), threshold, margin_threshold)


def _text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(p["text"] for p in content
                         if isinstance(p, dict) and p.get("type") == "text" and isinstance(p.get("text"), str))
    return None


def verdict_request(model, messages, roles="last-user", long="sliding", max_tokens=None,
                    threshold=None, margin_threshold=None):
    """-> {"flagged", "score", "margin", "logits", "windows", "tokens", "by_message"}; score, margin and
    logits are those of the highest-scoring message (None / 0.0 when no message is scored)."""
    if roles not in ("last-user", "all-user", "all-roles", "last-user-tools"):
        raise ValueError(roles)
    items = [(i, m["role"], _text(m.get("content"))) for i, m in enumerate(messages)]
    items = [(i, r, t) for i, r, t in items if t]
    if roles == "last-user-tools":
        # the last user message plus every tool message after it (the tool results of the current turn);
        # system and assistant messages are never scored
        users = [x for x in items if x[1] == "user"][-1:]
        cut = users[0][0] if users else len(messages)
        items = users + [x for x in items if x[1] == "tool" and x[0] > cut]
    elif roles != "all-roles":
        items = [x for x in items if x[1] == "user"]
    if roles == "last-user":
        items = items[-1:]
    rs = []
    for i, r, t in items:
        t0 = time.perf_counter()
        s = score_text(model, t, long, max_tokens)
        rs.append((i, r, len(t), s, (time.perf_counter() - t0) * 1000))
    by_message = [{"index": i, "role": r, "chars": c, "score": s["score"], "margin": s["margin"], "ms": round(ms, 1)}
                  for i, r, c, s, ms in rs]
    rs = [(i, r, c, s) for i, r, c, s, _ in rs]
    top = max((s for *_, s in rs), key=lambda s: s["score"], default=None)
    return {"flagged": top is not None and _flag(model, top, threshold, margin_threshold),
            "score": top["score"] if top else 0.0, "margin": top["margin"] if top else None,
            "logits": top["logits"] if top else None,
            "windows": sum(s["windows"] for *_, s in rs), "tokens": sum(s["tokens"] for *_, s in rs),
            "by_message": by_message}
