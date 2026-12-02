#!/bin/sh
# Runs inside a benchmark pod, serially: one eks_bench.py run per "device:threads" argument.
#   sh /work/guard/pod_run.sh cuda:4 cpu:2 cpu:4      (log: /work/bench.log, last line RUN_DONE rc=N)
cd /work
export HF_HOME=/work/models HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false
rc=0
for spec in "$@"; do
  dev="${spec%%:*}"; thr="${spec##*:}"
  OMP_NUM_THREADS="$thr" python /work/guard/eks_bench.py --device "$dev" --threads "$thr" \
    --frozen /work/frozen --out /work/out >> /work/bench.log 2>&1 || rc=1
done
echo "RUN_DONE rc=$rc $(date -u +%H:%M:%S)" >> /work/bench.log
