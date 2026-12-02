"""In the benchmark pod: download the six ungated models at their pinned revisions (no token) into HF_HOME.
The two gated Prompt Guard 2 snapshots are not downloaded here; they are copied in by tar stream.
    HF_HOME=/work/models python fetch_models.py /work/guard/models.yaml
"""
import sys
import time

import yaml
from huggingface_hub import snapshot_download

for key, cfg in yaml.safe_load(open(sys.argv[1]))["models"].items():
    if cfg.get("status", "measured") != "measured":
        continue
    pats = ["*.safetensors", "*.json", "tokenizer*", "*.model", "*.txt"] + (["*.py"] if cfg["trust_remote_code"] else [])
    t = time.time()
    p = snapshot_download(cfg["repo"], revision=cfg["revision"], allow_patterns=pats)
    print(f"{key}: {cfg['repo']}@{cfg['revision'][:12]} in {time.time() - t:.0f}s", flush=True)
print("FETCH_DONE", flush=True)
