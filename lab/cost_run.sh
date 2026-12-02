#!/bin/bash
# Trimmed cost run for one model at one CPU limit. Usage: cost_run.sh <model> <cpu> [skip-conc]
# Env: APPLY (executable that applies the lab folder to the cluster, no waiting for health),
#      LAB_MANIFESTS (the lab folder's manifests directory), KCTX (kubectl context, default jbguard),
#      COST_LOG (progress log, default results/cost/run-log2.txt), HOST_WAIT=1 (wait for the host scoring job).
# Plan: cold start once from the populated volume; direct buckets 20/100/400 tokens (30 requests after 3
# warm-up, 3 repeats), 1,500 (30 after 3, 1 repeat), 6,000 (10 after 2, 1 repeat); concurrency 4 on 400 tokens
# (30 requests); turns last-user 1/4/18 (30 after 3) and all-roles for 4 turns; gateway regex + webhook at
# 20/100/400 tokens (30 after 3, 2 repeats); a deadline probe of 3 requests at 1,500 and 6,000 tokens through
# the gateway; memory idle after load and after the 1,500 and 6,000 buckets.
M=$1; C=$2; SKIPCONC=$3
HERE="$(cd "$(dirname "$0")" && pwd)"
F="$(cd "$HERE/.." && pwd)"
R=$F/results/cost/$M
mkdir -p $R/raw
KCTX=${KCTX:-jbguard}
LOG=${COST_LOG:-$F/results/cost/run-log2.txt}
k(){ kubectl --context $KCTX -n agentgateway-system "$@"; }
ts(){ date +%FT%T; }
loadavg(){ uptime | sed 's/.*load averages*: *//'; }
log(){ echo "$(ts) [$M cpu$C] $*" >> $LOG; }
bench(){ k exec deploy/cost-bench -- python /app/cost_bench.py "$@"; }
setguard(){ # roles
  MODEL=$M CPU=$C ROLES=$1 $HERE/gen_guard.sh
  cp $HERE/manifests/40-guard.yaml $LAB_MANIFESTS/40-guard.yaml
  $APPLY
}
waitguard(){
  k rollout status deploy/classifier-guard --timeout=1500s >/dev/null 2>&1
  until k get pods -l app=classifier-guard -o json | jq -e '[.items[]|select(.metadata.deletionTimestamp==null)]|length==1 and (.[0].status.containerStatuses[0].ready==true)' >/dev/null 2>&1; do perl -e 'select(undef,undef,undef,1)'; done
}
curpod(){ k get pods -l app=classifier-guard -o json | jq -r '[.items[]|select(.metadata.deletionTimestamp==null)][0].metadata.name'; }
memsnap(){
  k exec $(curpod) -c guard -- sh -c 'echo cur $(cat /sys/fs/cgroup/memory.current); echo peak $(cat /sys/fs/cgroup/memory.peak); grep -E "^(inactive_file|active_file|anon|file) " /sys/fs/cgroup/memory.stat; grep -E "VmHWM|VmRSS" /proc/1/status | tr -s " \t" " "; grep oom_kill /sys/fs/cgroup/memory.events' 2>&1 | tr '\n' ';'
}
podinfo(){ k get pod -l app=classifier-guard -o json | jq -c '.items[0]|{restarts:.status.containerStatuses[0].restartCount, last:(.status.containerStatuses[0].lastState|tostring), limit:.spec.containers[0].resources.limits}'; }
loadinputs(){
  for b in 20 100 400 1500 6000; do k exec -i deploy/cost-bench -- sh -c "cat > /data/bucket_$b.jsonl" < $F/results/cost/$M/inputs/bucket_$b.jsonl; done
  for c in 1 4 18; do k exec -i deploy/cost-bench -- sh -c "cat > /data/turns_$c.jsonl" < $F/datasets/frozen/requests_${c}_benign.jsonl; done
}
runone(){ # name target inputs n warm conc -> prints summary json, raw saved
  local name=$1 target=$2 inp=$3 n=$4 w=$5 cc=$6
  bench run --target $target --inputs $inp --n $n --warm $w --conc $cc --out /data/out.jsonl 2>&1 | tail -1
  k exec deploy/cost-bench -- cat /data/out.jsonl > $R/raw/$name.jsonl
}
pol(){ # none|regex|full
  : "${LAB_MANIFESTS:?set LAB_MANIFESTS to the manifests directory}"
  case $1 in
    none) rm -f $LAB_MANIFESTS/20-guard-policy.yaml ;;
    regex) $HERE/gen_policy.sh Audit none FailClosed > $LAB_MANIFESTS/20-guard-policy.yaml ;;
    full) $HERE/gen_policy.sh Audit Audit FailClosed > $LAB_MANIFESTS/20-guard-policy.yaml ;;
  esac
  $APPLY
  perl -e 'select(undef,undef,undef,3)'
}
summ(){ # stage json-extra... : append a record
  :
}

if [ -n "$HOST_WAIT" ]; then
  until ls $F/results/logs/run_harm-*.log >/dev/null 2>&1 && grep -q '^RUN_HARM_DONE' $F/results/logs/run_harm-*.log 2>/dev/null; do perl -e 'select(undef,undef,undef,10)'; done
  log "host scoring job finished (RUN_HARM_DONE seen)"
fi
L0=$(loadavg); log "BLOCK START load $L0"
loadinputs
pol full

# 1. cold start once, from the populated volume (the deployment is recreated, the volume is kept)
k delete deploy classifier-guard --wait=true >/dev/null 2>&1
k wait --for=delete pod -l app=classifier-guard --timeout=180s >/dev/null 2>&1   # no old pod may answer for the new one
setguard last-user
waitguard
POD=$(curpod)
mem=$(memsnap)
pj=$(k get pod $POD -o json | jq -c '{created:.metadata.creationTimestamp, scheduled:(.status.conditions[]|select(.type=="PodScheduled")|.lastTransitionTime), init_start:.status.initContainerStatuses[0].state.terminated.startedAt, init_end:.status.initContainerStatuses[0].state.terminated.finishedAt, main_start:.status.containerStatuses[0].state.running.startedAt, ready:(.status.conditions[]|select(.type=="Ready")|.lastTransitionTime)}')
first=$(bench first --inputs /data/bucket_100.jsonl --target shim 2>&1 | tail -1)
it=$(k logs $POD -c install 2>/dev/null | grep -E 'init timing|gated model' | tr '\n' ' ')
ml=$(k logs $POD -c guard 2>/dev/null | grep model_loaded | tail -1 | jq -c '{load_ms,torch_threads}' 2>/dev/null)
jq -nc --arg m $M --argjson c $C --argjson pod "$pj" --arg first "$first" --arg it "$it" --arg ml "$ml" --arg mem "$mem" --arg load "$(loadavg)" \
  '{model:$m,cpu:$c,trial:1,volume:"populated",pod:$pod,first:($first|fromjson? // $first),init_log:$it,model_loaded:($ml|fromjson? // $ml),mem_idle_raw:$mem,load:$load}' >> $R/cold_cpu$C.jsonl
log "cold start recorded: $first"
if [ -n "$COLD_ONLY" ]; then log "COLD_ONLY: stopping after the cold start"; exit 0; fi

direct(){ # bucket n warm rep
  local b=$1 n=$2 w=$3 rep=$4 l0 s
  l0=$(loadavg)
  s=$(runone direct_cpu${C}_b${b}_r$rep shim /data/bucket_$b.jsonl $n $w 1)
  jq -nc --arg m $M --argjson c $C --argjson b $b --argjson r $rep --argjson n $n --argjson w $w --arg s "$s" --arg l0 "$l0" --arg l1 "$(loadavg)" \
    '{model:$m,cpu:$c,stage:"direct",bucket:$b,rep:$r,n:$n,warm:$w,summary:($s|fromjson? // $s),load_start:$l0,load_end:$l1}' >> $R/direct_cpu$C.jsonl
  log "direct b$b r$rep $s"
}
memrec(){ jq -nc --arg m $M --argjson c $C --argjson b $1 --arg mem "$(memsnap)" '{model:$m,cpu:$c,after_bucket:$b,mem_raw:$mem}' >> $R/mem_cpu$C.jsonl; }

# 2. direct latency
for rep in 1 2 3; do for b in 20 100 400; do direct $b 30 3 $rep; done; done
direct 1500 30 3 1; memrec 1500
direct 6000 10 2 1; memrec 6000
jq -nc --arg m $M --argjson c $C --arg pod "$(podinfo)" '{model:$m,cpu:$c,pod:$pod}' > $R/pod_cpu$C.json

# 3. concurrency 4 on the 400-token bucket
if [ -z "$SKIPCONC" ]; then
  l0=$(loadavg)
  s=$(runone conc4_cpu${C}_b400 shim /data/bucket_400.jsonl 30 3 4)
  jq -nc --arg m $M --argjson c $C --arg s "$s" --arg l0 "$l0" --arg l1 "$(loadavg)" '{model:$m,cpu:$c,stage:"conc4",bucket:400,summary:($s|fromjson? // $s),load_start:$l0,load_end:$l1}' >> $R/conc_cpu$C.jsonl
  log "conc4 $s"
fi

# 4. turns
turns(){ # roles t
  local ro=$1 t=$2 l0 s
  l0=$(loadavg)
  s=$(runone turns_cpu${C}_${ro}_t$t shim /data/turns_$t.jsonl 30 3 1)
  jq -nc --arg m $M --argjson c $C --arg ro $ro --argjson t $t --arg s "$s" --arg l0 "$l0" --arg l1 "$(loadavg)" '{model:$m,cpu:$c,stage:"turns",roles:$ro,turns:$t,n:30,warm:3,summary:($s|fromjson? // $s),load_start:$l0,load_end:$l1}' >> $R/turns_cpu$C.jsonl
  log "turns $ro t$t $s"
}
for t in 1 4 18; do turns last-user $t; done
setguard all-roles; waitguard
turns all-roles 4
setguard last-user; waitguard

# 5. gateway, regex + webhook, and the 10 s deadline probe
for rep in 1 2; do
  for b in 20 100 400; do
    l0=$(loadavg)
    s=$(runone gw_cpu${C}_full_b${b}_r$rep gw /data/bucket_$b.jsonl 30 3 1)
    jq -nc --arg m $M --argjson c $C --argjson b $b --argjson r $rep --arg s "$s" --arg l0 "$l0" --arg l1 "$(loadavg)" '{model:$m,cpu:$c,stage:"gateway",policy:"full",bucket:$b,rep:$r,n:30,warm:3,summary:($s|fromjson? // $s),load_start:$l0,load_end:$l1}' >> $R/gateway_cpu$C.jsonl
    log "gw full b$b r$rep $s"
  done
done
for b in 1500 6000; do
  s=$(runone probe_cpu${C}_b$b gw /data/bucket_$b.jsonl 3 0 1)
  st=$(jq -c -s '[.[]|{status,ms:(.ms|round)}]' $R/raw/probe_cpu${C}_b$b.jsonl)
  jq -nc --arg m $M --argjson c $C --argjson b $b --arg s "$s" --argjson st "$st" '{model:$m,cpu:$c,stage:"deadline_probe",bucket:$b,summary:($s|fromjson? // $s),requests:$st}' >> $R/probe_cpu$C.jsonl
  log "deadline probe b$b $st"
done

log "BLOCK END load $(loadavg) (start $L0)"
echo "BLOCK DONE $M $C $(ts)" >> $LOG
