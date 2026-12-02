"""Download the pinned model files (safetensors, config, tokenizer; no token) into HF_HOME. Reads models.yaml."""
import os
import sys
import time

import yaml
from huggingface_hub import snapshot_download

key = os.environ.get("GUARD_MODEL", "horizon-small")
here = os.path.dirname(os.path.abspath(__file__))
gated = os.path.join(here, "models-gated.yaml")
if os.path.exists(gated) and key in yaml.safe_load(open(gated))["models"]:
    # gated checkpoint: never downloaded here (no token in the cluster); the snapshot is copied into the volume
    g = yaml.safe_load(open(gated))["models"][key]
    snap = os.path.join(os.environ.get("HF_HOME", ""), "hub", "models--" + g["repo"].replace("/", "--"), "snapshots", g["revision"])
    print(f"gated model {key}: snapshot {'present' if os.path.isdir(snap) else 'MISSING'} at {snap}", flush=True)
    sys.exit(0)
cfg = yaml.safe_load(open(os.path.join(here, "models.yaml")))["models"][key]
t = time.time()
p = snapshot_download(cfg["repo"], revision=cfg["revision"],
                      allow_patterns=["*.safetensors", "*.json", "tokenizer*", "*.model", "*.txt"])
print(f"downloaded {cfg['repo']}@{cfg['revision']} to {p} in {time.time() - t:.1f}s", flush=True)
