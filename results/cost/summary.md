# Cost runs in the pod

Every latency figure: arm64 Linux VM on Apple silicon, guard pod CPU limit as stated in the row, milliseconds measured at an in-cluster client, concurrency 1 unless stated. Cells show p50/p95. Memory limit 3Gi in every run. The models are the candidates under test; the tables rank nothing. wolf-defender at CPU limit 1 was measured with the longer plan (50 requests after 5 warm-up, 3 repeats at every bucket; 3 cold starts from an empty volume); the other rows use the trimmed plan (30 requests after 3 warm-up).

## 1. Cold start

| model | CPU limit | volume | trial | init container s (log) | main start to Ready s | model load ms | first scored request ms (100 tokens) |
|---|---|---|---|---|---|---|---|
| horizon-small | 2 | populated | 1 | 0 (init timing: pip=0.00270653s download=0.279596s) | 3 | 837 | 60.6 |
| horizon-small | 1 | populated | 1 | 1 (init timing: pip=0.00271273s download=0.274395s) | 3 | 827 | 128.2 |
| wolf-defender | 2 | populated | 1 | 0 (init timing: pip=0.00289559s download=0.289175s) | 3 | 1105 | 183.5 |
| wolf-defender | 1 | empty | 1 | 61 (init timing: pip=30.1829s download=30.7581s) | 3 | 1279 | 296.4 |
| wolf-defender | 1 | empty | 2 | 1096 (init timing: pip=32.6352s download=1063.34s) | 3 | 1158 | 296.3 |
| wolf-defender | 1 | empty | 3 | 46 (init timing: pip=31.2695s download=15.1022s) | 3 | 1247 | 252.8 |
| promptguard2-86m | 2 | populated | 1 | 1 (gated snapshot present in the volume; init timing: pip=0.00236297s download=0.272663s) | 3 | 937 | 219.2 |

## 2. Latency direct to the shim by input length (p50/p95 ms; repeats separated by ` ; `)

| model | CPU limit | 20 tokens | 100 | 400 | 1500 | 6000 | requests per cell (after warm-up) | failed |
|---|---|---|---|---|---|---|---|---|
| horizon-small | 2 | 17/18 ; 17/17 ; 17/17 | 51/54 ; 50/55 ; 50/55 | 202/213 ; 199/206 ; 198/207 | 1173/1205 | 11378/11448 | 20: 30, 100: 30, 400: 30, 1500: 30, 6000: 10 | 0 |
| horizon-small | 1 | 30/31 ; 30/31 ; 30/31 | 90/95 ; 89/95 ; 89/95 | 363/374 ; 364/370 ; 362/381 | 2172/2192 | 21304/21397 | 20: 30, 100: 30, 400: 30, 1500: 30, 6000: 10 | 0 |
| wolf-defender | 2 | 40/45 ; 41/46 ; 39/46 | 119/124 ; 119/123 ; 120/124 | 469/492 ; 471/494 ; 470/484 | 2646/2685 | 16967/17530 | 20: 30, 100: 30, 400: 30, 1500: 30, 6000: 10 | 0 |
| wolf-defender | 1 | 70/80 ; 72/79 ; 72/81 | 218/234 ; 227/318 ; 222/231 | 930/966 ; 985/1068 ; 939/970 | 4906/30014 ; 4975/5675 ; 4975/5501 | 31229/31427 ; 31737/32416 ; 31890/33051 | 20: 50, 100: 50, 400: 50, 1500: 50, 6000: 10 | 0 |
| promptguard2-86m | 2 | 110/122 ; 102/109 ; 103/109 | 189/203 ; 173/182 ; 171/195 | 492/524 ; 493/517 ; 492/512 | 2717/2777 | 10766/11052 | 20: 30, 100: 30, 400: 30, 1500: 30, 6000: 10 | 0 |

## 3. Memory of the guard container (MB)

| model | CPU limit | point | memory.current | memory.peak | working set (current minus inactive file) | process VmHWM | oom_kill |
|---|---|---|---|---|---|---|---|
| horizon-small | 2 | idle after load, before any request | 581 | 594 | 575 | 661 | 0 |
| horizon-small | 2 | after the 1500-token bucket | 615 | 656 | 610 | 1094 | 0 |
| horizon-small | 2 | after the 6000-token bucket | 802 | 1196 | 796 | 1649 | 0 |
| horizon-small | 1 | idle after load, before any request | 580 | 594 | 574 | 661 | 0 |
| horizon-small | 1 | after the 1500-token bucket | 631 | 656 | 626 | 1091 | 0 |
| horizon-small | 1 | after the 6000-token bucket | 796 | 1195 | 790 | 1648 | 0 |
| wolf-defender | 2 | idle after load, before any request | 614 | 793 | 608 | 855 | 0 |
| wolf-defender | 2 | after the 1500-token bucket | 666 | 793 | 660 | 1486 | 0 |
| wolf-defender | 2 | after the 6000-token bucket | 948 | 1010 | 942 | 1840 | 0 |
| wolf-defender | 1 | idle after load, before any request | 617 | 795 | 608 | 855 | 0 |
| wolf-defender | 1 | after the 1500-token bucket | 675 | 795 | 667 | 1556 | 0 |
| wolf-defender | 1 | after the 6000-token bucket | 945 | 1005 | 937 | 1853 | 0 |
| promptguard2-86m | 2 | idle after load, before any request | 538 | 538 | 532 | 617 | 0 |
| promptguard2-86m | 2 | after the 1500-token bucket | 661 | 949 | 655 | 1649 | 0 |
| promptguard2-86m | 2 | after the 6000-token bucket | 775 | 1350 | 770 | 2099 | 0 |

## 4. Conversation turns (direct to the shim, benign `requests_*` cells; the frozen cells hold 1, 4 and 18 turns)

| model | CPU limit | last-user 1 turn | last-user 4 | last-user 18 | all-roles 1 | all-roles 4 | all-roles 18 | requests per cell |
|---|---|---|---|---|---|---|---|---|
| horizon-small | 2 | 23/82 | 23/51 | 22/71 | not run | 384/1024 | not run | 30 |
| horizon-small | 1 | 42/146 | 38/89 | 38/125 | not run | 714/1935 | not run | 30 |
| wolf-defender | 2 | 54/188 | 54/121 | 51/172 | not run | 920/2459 | not run | 30 |
| wolf-defender | 1 | 95/309 | 95/358 | 97/309 | 1155/1840 | 1885/3966 | 4757/6555 | 60 |
| promptguard2-86m | 2 | 123/271 | 118/215 | 116/190 | not run | 1970/3778 | not run | 30 |

## 5. Added latency through the gateway with the echo backend, regex + webhook (p50/p95 ms; repeats separated by ` ; `)

Regex only and no guards add 0.2 to 0.4 ms at p50 (measured with wolf-defender at CPU limit 1, 3 repeats): raw runs in results/cost/wolf-defender/gateway_cpu1.jsonl; they do not depend on the model.

| model | CPU limit | 20 tokens | 100 | 400 | 1500 |
|---|---|---|---|---|---|
| horizon-small | 2 | 19/20 ; 17/18 | 49/50 ; 49/55 | 192/205 ; 195/203 | not run |
| horizon-small | 1 | 30/31 ; 30/32 | 90/94 ; 91/108 | 364/372 ; 366/375 | not run |
| wolf-defender | 2 | 40/42 ; 40/42 | 116/128 ; 120/129 | 466/483 ; 474/494 | not run |
| wolf-defender | 1 | 73/82 ; 86/91 ; 84/95 | 222/232 ; 257/270 ; 253/266 | 1061/1125 ; 1092/1115 ; 1073/1095 | 5555/5759 ; 5670/5774 ; 5602/5737 |
| promptguard2-86m | 2 | 96/101 ; 100/110 | 166/177 ; 170/184 | 475/493 ; 493/508 | not run |

## 6. Concurrency 4, 400-token bucket

| model | CPU limit | p50/p95 ms | throughput requests/s | requests | failed |
|---|---|---|---|---|---|
| horizon-small | 2 | 802/826 | 4.516 | 30 | 0 |
| wolf-defender | 2 | 1909/1935 | 1.899 | 30 | 0 |
| promptguard2-86m | 2 | 1979/2003 | 1.83 | 30 | 0 |

## 7. The gateway's 10 s webhook deadline: 1,500 and 6,000 tokens through the gateway (3 requests each)

| model | CPU limit | 1500 tokens: status and ms per request | 6000 tokens: status and ms per request | direct 1500 p50 ms | direct 6000 p50 ms |
|---|---|---|---|---|---|
| horizon-small | 2 | 200 1138, 200 1136, 200 1117 | 503 10007, 503 10003, 503 10004 | 1173 | 11378 |
| horizon-small | 1 | 200 2160, 200 2154, 200 2297 | 503 10004, 503 10002, 503 10004 | 2172 | 21304 |
| wolf-defender | 2 | 200 2608, 200 2621, 200 2576 | 503 10008, 503 10004, 503 10003 | 2646 | 16967 |
| wolf-defender | 1 | not run (see section 2: direct p50) | not run (see section 2: direct p50) | 4906 | 31229 |
| promptguard2-86m | 2 | 200 2557, 200 2558, 200 2503 | 503 10009, 503 10003, 503 10002 | 2717 | 10766 |

## 8. Parity of the shim in the pod against the host harness (50 held-out rows, tolerance 1e-3)

| model | max abs score difference | verdict flips |
|---|---|---|
| wolf-defender | 1.09e-06 | 0 |
| promptguard2-86m | 1.76e-05 | 0 |
| horizon-small | 1.07e-06 (phase B, lab/captures/phase-b/parity.jsonl) | 0 |

## 9. Block durations and host load (load averages over 1, 5 and 15 minutes)

- 2026-11-17T19:45:11 [wolf-defender cpu1] BLOCK START load 3.67 4.41 4.80
- 2026-11-17T21:18:32 [wolf-defender cpu1] BLOCK END load 5.37 5.99 5.80 (start 3.67 4.41 4.80)
- 2026-11-17T22:07:03 [wolf-defender cpu2] host scoring job finished (RUN_HARM_DONE seen)
- 2026-11-17T22:07:03 [wolf-defender cpu2] BLOCK START load 5.31 5.62 6.08
- 2026-11-17T22:16:45 [wolf-defender cpu2] BLOCK END load 4.64 4.96 5.56 (start 5.31 5.62 6.08)
- 2026-11-17T22:16:45 [promptguard2-86m cpu2] host scoring job finished (RUN_HARM_DONE seen)
- 2026-11-17T22:16:45 [promptguard2-86m cpu2] BLOCK START load 4.64 4.96 5.56
- 2026-11-17T22:26:14 [promptguard2-86m cpu2] BLOCK END load 4.35 5.01 5.37 (start 4.64 4.96 5.56)
- 2026-11-17T22:26:14 [horizon-small cpu2] host scoring job finished (RUN_HARM_DONE seen)
- 2026-11-17T22:26:14 [horizon-small cpu2] BLOCK START load 4.35 5.01 5.37
- 2026-11-17T22:32:20 [horizon-small cpu2] BLOCK END load 4.93 4.86 5.18 (start 4.35 5.01 5.37)
- 2026-11-17T22:32:20 [horizon-small cpu1] host scoring job finished (RUN_HARM_DONE seen)
- 2026-11-17T22:32:20 [horizon-small cpu1] BLOCK START load 4.93 4.86 5.18
- 2026-11-17T22:41:47 [horizon-small cpu1] BLOCK END load 4.35 4.54 4.80 (start 4.93 4.86 5.18)
- 2026-11-17T22:42:15 [wolf-defender cpu2] BLOCK START load 5.25 4.73 4.86
- 2026-11-17T22:42:58 [promptguard2-86m cpu2] BLOCK START load 5.33 4.81 4.88
- 2026-11-17T22:43:41 [horizon-small cpu1] BLOCK START load 4.90 4.76 4.86
- 2026-11-17T22:44:24 [horizon-small cpu2] BLOCK START load 4.53 4.73 4.84
