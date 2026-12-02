"""Download one model at its pinned revision into HF_HOME (safetensors, config, tokenizer; no ONNX).

usage: HF_HOME=<lab>/models python fetch.py <key> [code]   ('code' = only *.py, for review)
"""
import os, sys, pathlib, yaml
from huggingface_hub import snapshot_download

here = pathlib.Path(__file__).parent
cfg = yaml.safe_load((here / "models.yaml").read_text())["models"][sys.argv[1]]
assert os.environ.get("HF_HOME", "").rstrip("/").endswith("/models"), "set HF_HOME to <repo>/models"
if len(sys.argv) > 2 and sys.argv[2] == "code":
    p = snapshot_download(cfg["repo"], revision=cfg["revision"], allow_patterns=["*.py"],
                          local_dir=os.environ["HF_HOME"] + "/piguard-code-review")
else:
    p = snapshot_download(cfg["repo"], revision=cfg["revision"], allow_patterns=[
        "*.json", "*.safetensors", "spm.model", "*.model", "README.md", "LICENSE"],
        ignore_patterns=["onnx/*", "*.onnx", "*.onnx.data", "code/*", "eval/*", "evaluation/*", "training/*", "assets/*"])
print(p)
