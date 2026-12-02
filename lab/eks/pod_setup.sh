#!/bin/sh
# Runs inside a benchmark pod: installs the pinned runtime and downloads the six ungated models.
#   sh /work/guard/pod_setup.sh cpu|gpu      (log: /work/setup.log, last line SETUP_DONE rc=N)
# cpu: the hash-pinned lock of the local lab pod (torch 2.15.0+cpu); if the lock has no hash for this platform,
#      the same versions are installed without hashes and the log says so.
# gpu: torch 2.15.0 with CUDA from the first PyTorch index that has it; the other packages at the lock's versions.
set -u
MODE="$1"
cd /work
{
  rc=0
  if [ "$MODE" = cpu ]; then
    pip install --no-cache-dir --require-hashes --only-binary=:all: \
      --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple \
      -r /work/guard/requirements-shim.txt || {
        echo "HASH-PINNED INSTALL FAILED: installing the same versions without hashes"
        pip install --no-cache-dir --only-binary=:all: --index-url https://download.pytorch.org/whl/cpu \
          --extra-index-url https://pypi.org/simple torch==2.15.0+cpu transformers==5.23.0 pyyaml==6.0.3 \
          sentencepiece==0.2.3 protobuf==7.36.2 numpy==2.5.5 huggingface-hub==2.4.0 tokenizers==0.23.3 \
          safetensors==0.8.0 || rc=1
      }
  else
    ok=0
    for cu in cu130 cu129 cu128 cu126 cu124; do
      if pip install --no-cache-dir --only-binary=:all: --index-url https://download.pytorch.org/whl/$cu \
           --extra-index-url https://pypi.org/simple "torch==2.15.0+$cu"; then
        echo "TORCH_CUDA_INDEX $cu"; ok=1; break
      fi
    done
    [ $ok = 1 ] || rc=1
    pip install --no-cache-dir --only-binary=:all: transformers==5.23.0 pyyaml==6.0.3 sentencepiece==0.2.3 \
      protobuf==7.36.2 numpy==2.5.5 huggingface-hub==2.4.0 tokenizers==0.23.3 safetensors==0.8.0 || rc=1
  fi
  python -c 'import torch, transformers; print("VERSIONS", torch.__version__, transformers.__version__, "cuda", torch.cuda.is_available())' || rc=1
  HF_HOME=/work/models python /work/guard/fetch_models.py /work/guard/models.yaml || rc=1
  echo "SETUP_DONE rc=$rc"
} > /work/setup.log 2>&1
