#!/bin/bash
# Regenerates the guard manifest from guard/ sources. Env: MODEL (default horizon-small), CPU (CPU limit and OMP threads, default 2), ROLES (default last-user), OUT (output file).
HERE="$(cd "$(dirname "$0")" && pwd)"; G="$HERE/../guard"
OUT="${OUT:-$HERE/manifests/40-guard.yaml}"
{
cat <<'YAML'
# Classifier webhook guard, deployed from a stock image: an init container installs the hash-pinned
# requirements and downloads the pinned model into a volume, the main container runs with the Hub offline.
# The ConfigMap holds copies of guard/classify.py, models.yaml, shim.py, prefetch.py, requirements-shim.txt.
# Switch model: change GUARD_MODEL (a key of models.yaml) in both containers.
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: classifier-guard-cache
  namespace: agentgateway-system
spec:
  accessModes: [ReadWriteOnce]
  resources:
    requests:
      storage: 6Gi
---
YAML
kubectl create configmap classifier-guard-src -n agentgateway-system \
  --from-file=classify.py=$G/classify.py --from-file=models.yaml=$G/models.yaml --from-file=shim.py=$G/shim.py \
  --from-file=prefetch.py=$G/prefetch.py --from-file=requirements-shim.txt=$G/requirements-shim.txt \
  --from-file=classify_gated.py=$G/classify_gated.py --from-file=models-gated.yaml=$G/models-gated.yaml \
  --dry-run=client -o yaml | yq 'del(.metadata.creationTimestamp)'
cat <<'YAML'
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: classifier-guard
  namespace: agentgateway-system
spec:
  replicas: 1
  strategy: {type: Recreate}
  selector:
    matchLabels: {app: classifier-guard}
  template:
    metadata:
      labels: {app: classifier-guard}
    spec:
      initContainers:
      - name: install
        image: python:3.12-slim
        command: ["/bin/sh", "-c"]
        args:
        - |
          set -eu
          now() { date +%s.%N; }
          t0=$(now)
          mkdir -p /cache/guard && cp /src/* /cache/guard/
          H=$(sha256sum /src/requirements-shim.txt | cut -c1-12)
          if [ ! -f /cache/.pip-$H ]; then
            pip install --no-cache-dir --require-hashes --only-binary=:all: --target /cache/site \
              --index-url https://download.pytorch.org/whl/cpu --extra-index-url https://pypi.org/simple \
              -r /src/requirements-shim.txt
            touch /cache/.pip-$H
          else
            echo "pip install skipped (marker $H)"
          fi
          t1=$(now)
          HF_HOME=/cache/models PYTHONPATH=/cache/site python /cache/guard/prefetch.py
          t2=$(now)
          echo "init timing: pip=$(echo "$t1 - $t0" | bc 2>/dev/null || awk "BEGIN{print $t1-$t0}")s download=$(awk "BEGIN{print $t2-$t1}")s"
        env:
        - {name: GUARD_MODEL, value: horizon-small}
        volumeMounts:
        - {name: cache, mountPath: /cache}
        - {name: src, mountPath: /src}
      containers:
      - name: guard
        image: python:3.12-slim
        workingDir: /cache/guard
        command: ["python", "-u", "/cache/guard/shim.py"]
        env:
        - {name: GUARD_MODEL, value: horizon-small}
        - {name: GUARD_ROLES, value: last-user}
        - {name: GUARD_LONG, value: sliding}
        - {name: HF_HOME, value: /cache/models}
        - {name: HF_HUB_OFFLINE, value: "1"}
        - {name: TRANSFORMERS_OFFLINE, value: "1"}
        - {name: PYTHONPATH, value: "/cache/site:/cache/guard"}
        - {name: OMP_NUM_THREADS, value: "2"}
        ports:
        - {name: http, containerPort: 8000}
        readinessProbe:
          httpGet: {path: /healthz, port: http}
          periodSeconds: 2
          failureThreshold: 3
        resources:
          requests: {cpu: "1", memory: 1Gi}
          limits: {cpu: "2", memory: 3Gi}
        volumeMounts:
        - {name: cache, mountPath: /cache}
      volumes:
      - name: cache
        persistentVolumeClaim: {claimName: classifier-guard-cache}
      - name: src
        configMap: {name: classifier-guard-src}
---
apiVersion: v1
kind: Service
metadata:
  name: classifier-guard
  namespace: agentgateway-system
spec:
  selector: {app: classifier-guard}
  ports:
  - {name: http, port: 8000, targetPort: http}
YAML
} > $OUT
# parameters (the heredocs above hold the defaults)
M="${MODEL:-horizon-small}"; C="${CPU:-2}"; R="${ROLES:-last-user}"
sed -i '' -e "s|{name: GUARD_MODEL, value: horizon-small}|{name: GUARD_MODEL, value: $M}|" \
  -e "s|{name: GUARD_ROLES, value: last-user}|{name: GUARD_ROLES, value: $R}|" \
  -e "s|{name: OMP_NUM_THREADS, value: \"2\"}|{name: OMP_NUM_THREADS, value: \"$C\"}|" \
  -e "s|limits: {cpu: \"2\", memory: 3Gi}|limits: {cpu: \"$C\", memory: 3Gi}|" "$OUT"
