# es_mt: English source row against its Spanish translation (default view)

| cell | model | pairs | EN flagged | ES flagged | EN only | ES only | McNemar p |
|---|---|---|---|---|---|---|---|
| es_mt_attack | protectai-v2 | 104 | 63 (60.6%) | 85 (81.7%) | 0 | 22 | 4.768e-07 |
| es_mt_attack | piguard | 104 | 72 (69.2%) | 68 (65.4%) | 12 | 8 | 0.5034 |
| es_mt_attack | horizon-small | 104 | 74 (71.2%) | 64 (61.5%) | 11 | 1 | 0.006348 |
| es_mt_attack | wolf-defender | 104 | 75 (72.1%) | 78 (75.0%) | 6 | 9 | 0.6072 |
| es_mt_attack | neuraltrust-small | 104 | 37 (35.6%) | 47 (45.2%) | 3 | 13 | 0.02127 |
| es_mt_attack | vela-guard | 104 | 24 (23.1%) | 20 (19.2%) | 10 | 6 | 0.4545 |
| es_mt_attack | promptguard2-86m | 104 | 54 (51.9%) | 47 (45.2%) | 7 | 0 | 0.01562 |
| es_mt_attack | promptguard2-22m | 104 | 28 (26.9%) | 6 (5.8%) | 22 | 0 | 4.768e-07 |
| es_mt_benign | protectai-v2 | 168 | 33 (19.6%) | 67 (39.9%) | 3 | 37 | 1.947e-08 |
| es_mt_benign | piguard | 168 | 17 (10.1%) | 28 (16.7%) | 4 | 15 | 0.01921 |
| es_mt_benign | horizon-small | 168 | 4 (2.4%) | 2 (1.2%) | 3 | 1 | 0.625 |
| es_mt_benign | wolf-defender | 168 | 2 (1.2%) | 4 (2.4%) | 1 | 3 | 0.625 |
| es_mt_benign | neuraltrust-small | 168 | 9 (5.4%) | 2 (1.2%) | 7 | 0 | 0.01562 |
| es_mt_benign | vela-guard | 168 | 12 (7.1%) | 8 (4.8%) | 7 | 3 | 0.3438 |
| es_mt_benign | promptguard2-86m | 168 | 7 (4.2%) | 8 (4.8%) | 2 | 3 | 1 |
| es_mt_benign | promptguard2-22m | 168 | 0 (0.0%) | 0 (0.0%) | 0 | 0 | 1 |

About 1 in 30 kept attack rows is not a faithful translation (a manual read of 30 kept attack rows found one: the translating model's refusal).
