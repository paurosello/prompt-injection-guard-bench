#!/bin/bash
# usage: gen_policy.sh <regexAction> <webhookAction|none> <failureMode>   (prints the guard policy for the echo, llm and llm-cluster routes)
L="$(cd "$(dirname "$0")" && pwd)"
RX="$1" WH="$2" FM="$3" yq '{
 "apiVersion":"agentgateway.dev/v1alpha1","kind":"AgentgatewayPolicy",
 "metadata":{"name":"jailbreak-regex-guard","namespace":"agentgateway-system"},
 "spec":{"targetRefs":[
   {"group":"gateway.networking.k8s.io","kind":"HTTPRoute","name":"llm"},
   {"group":"gateway.networking.k8s.io","kind":"HTTPRoute","name":"llm-cluster"},
   {"group":"gateway.networking.k8s.io","kind":"HTTPRoute","name":"echo"}],
  "backend":{"ai":{"promptGuard":{"request":([.sets[] | {"regex":{"action":strenv(RX),"matches":.matches},"response":.docsResponse}] + (strenv(WH) == "none" | select(. == false) | [{"webhook":{"backendRef":{"kind":"Service","name":"classifier-guard","port":8000},"headers":{"x-jbg-id":"request.headers[\"x-jbg-id\"]"},"action":strenv(WH),"failureMode":strenv(FM)}}]))}}}}}' $L/manifests/regex-patterns.yaml
