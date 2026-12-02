"""Download one gated model at its pinned revision into HF_HOME (safetensors, config, tokenizer, card, licence).

usage: HF_HOME=<lab>/models HF_TOKEN_PATH=~/.cache/huggingface/token python fetch_gated.py <key>   (keys from models-gated.yaml)
The token file is read by huggingface_hub only; it is never copied or printed. Scoring stays offline.
"""
import os, sys, pathlib, yaml
from huggingface_hub import snapshot_download

here = pathlib.Path(__file__).parent
cfg = yaml.safe_load((here / "models-gated.yaml").read_text())["models"][sys.argv[1]]
assert os.environ.get("HF_HOME", "").rstrip("/").endswith("/models"), "set HF_HOME to <repo>/models"
print(snapshot_download(cfg["repo"], revision=cfg["revision"], allow_patterns=[
    "*.json", "*.safetensors", "README.md", "MODEL_CARD.md", "LICENSE", "USE_POLICY.md"]))
