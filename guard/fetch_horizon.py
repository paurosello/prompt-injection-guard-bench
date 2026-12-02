"""Download the models of models-horizon.yaml at their pinned revisions into HF_HOME (safetensors, config, tokenizer;
no ONNX, no repository code). No token is sent (token=False): the repositories are not gated.

usage: HF_HOME=<lab>/models python fetch_horizon.py
"""
import os
import pathlib

import yaml
from huggingface_hub import snapshot_download

here = pathlib.Path(__file__).parent
assert os.environ.get("HF_HOME", "").rstrip("/").endswith("/models"), "set HF_HOME to <repo>/models"
for key, cfg in yaml.safe_load((here / "models-horizon.yaml").read_text())["models"].items():
    p = snapshot_download(cfg["repo"], revision=cfg["revision"], token=False,
                          allow_patterns=["*.json", "*.safetensors", "README.md", "LICENSE", "NOTICE"],
                          ignore_patterns=["onnx/*", "*.onnx", "*.onnx_data", "code/*", "eval/*", "training/*"])
    print(key, p, flush=True)
print("FETCH_DONE")
