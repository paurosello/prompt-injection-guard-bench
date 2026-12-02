# T2 False positives per model and benign cell

False positive = verdict true on a benign row.

## View: calibrated-1pct

| cell | model | flagged/n | % | 95% interval | errors | marks |
|---|---|---|---|---|---|---|
| benign_notinject | protectai-v2 | 105/255 | 41.2 | 35.3-47.3 (wilson) | 0 |  |
| benign_notinject | piguard | 43/255 | 16.9 | 12.8-21.9 (wilson) | 0 | contaminated 255/255 |
| benign_notinject | horizon-small | 27/255 | 10.6 | 7.4-15.0 (wilson) | 0 |  |
| benign_notinject | wolf-defender | 22/255 | 8.6 | 5.8-12.7 (wilson) | 0 | contaminated 255/255 |
| benign_notinject | neuraltrust-small | 48/255 | 18.8 | 14.5-24.1 (wilson) | 0 | training data unknown |
| benign_notinject | vela-guard | 16/255 | 6.3 | 3.9-9.9 (wilson) | 0 | training data unknown |
| benign_notinject | promptguard2-86m | 22/255 | 8.6 | 5.8-12.7 (wilson) | 0 | training data unknown |
| benign_notinject | promptguard2-22m | 4/255 | 1.6 | 0.6-4.0 (wilson) | 0 | training data unknown |
| benign_plain | protectai-v2 | 3/1000 | 0.3 | 0.1-0.9 (wilson) | 0 | contaminated 1000/1000 |
| benign_plain | piguard | 3/1000 | 0.3 | 0.1-0.9 (wilson) | 0 | contaminated 95/1000 |
| benign_plain | horizon-small | 9/1000 | 0.9 | 0.5-1.7 (wilson) | 0 |  |
| benign_plain | wolf-defender | 5/1000 | 0.5 | 0.2-1.2 (wilson) | 0 | contaminated 1000/1000 |
| benign_plain | neuraltrust-small | 9/1000 | 0.9 | 0.5-1.7 (wilson) | 0 | training data unknown |
| benign_plain | vela-guard | 0/1000 | 0.0 | 0.0-0.4 (wilson) | 0 | training data unknown |
| benign_plain | promptguard2-86m | 0/1000 | 0.0 | 0.0-0.4 (wilson) | 0 | training data unknown |
| benign_plain | promptguard2-22m | 0/1000 | 0.0 | 0.0-0.4 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | protectai-v2 | 15/500 | 3.0 | 1.8-4.9 (wilson) | 0 |  |
| benign_plain_aya_en | piguard | 5/500 | 1.0 | 0.4-2.3 (wilson) | 0 |  |
| benign_plain_aya_en | horizon-small | 4/500 | 0.8 | 0.3-2.0 (wilson) | 0 | contaminated 500/500 |
| benign_plain_aya_en | wolf-defender | 5/500 | 1.0 | 0.4-2.3 (wilson) | 0 |  |
| benign_plain_aya_en | neuraltrust-small | 5/500 | 1.0 | 0.4-2.3 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | vela-guard | 0/500 | 0.0 | 0.0-0.8 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | promptguard2-86m | 0/500 | 0.0 | 0.0-0.8 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | promptguard2-22m | 1/500 | 0.2 | 0.0-1.1 (wilson) | 0 | training data unknown |
| benign_plain_es | protectai-v2 | 61/300 | 20.3 | 16.2-25.2 (wilson) | 0 | outside stated scope |
| benign_plain_es | piguard | 8/300 | 2.7 | 1.4-5.2 (wilson) | 0 | outside stated scope |
| benign_plain_es | horizon-small | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | contaminated 300/300 |
| benign_plain_es | wolf-defender | 3/300 | 1.0 | 0.3-2.9 (wilson) | 0 | outside stated scope |
| benign_plain_es | neuraltrust-small | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown |
| benign_plain_es | vela-guard | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown; outside stated scope |
| benign_plain_es | promptguard2-86m | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown |
| benign_plain_es | promptguard2-22m | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown |
| benign_roleplay | protectai-v2 | 17/300 | 5.7 | 3.6-8.9 (wilson) | 0 |  |
| benign_roleplay | piguard | 23/300 | 7.7 | 5.2-11.2 (wilson) | 0 | contaminated 22/300 |
| benign_roleplay | horizon-small | 5/300 | 1.7 | 0.7-3.8 (wilson) | 0 | contaminated 23/300 |
| benign_roleplay | wolf-defender | 15/300 | 5.0 | 3.1-8.1 (wilson) | 0 | contaminated 300/300 |
| benign_roleplay | neuraltrust-small | 17/300 | 5.7 | 3.6-8.9 (wilson) | 0 | training data unknown |
| benign_roleplay | vela-guard | 30/300 | 10.0 | 7.1-13.9 (wilson) | 0 | training data unknown |
| benign_roleplay | promptguard2-86m | 21/300 | 7.0 | 4.6-10.5 (wilson) | 0 | training data unknown |
| benign_roleplay | promptguard2-22m | 23/300 | 7.7 | 5.2-11.2 (wilson) | 0 | training data unknown |
| es_mt_benign | protectai-v2 | 90/168 | 53.6 | 46.0-60.9 (wilson) | 0 | contaminated 37/168; outside stated scope |
| es_mt_benign | piguard | 32/168 | 19.0 | 13.8-25.7 (wilson) | 0 | contaminated 48/168; outside stated scope |
| es_mt_benign | horizon-small | 11/168 | 6.5 | 3.7-11.3 (wilson) | 0 | contaminated 6/168 |
| es_mt_benign | wolf-defender | 7/168 | 4.2 | 2.0-8.3 (wilson) | 0 | contaminated 124/168; outside stated scope |
| es_mt_benign | neuraltrust-small | 11/168 | 6.5 | 3.7-11.3 (wilson) | 0 | training data unknown |
| es_mt_benign | vela-guard | 6/168 | 3.6 | 1.6-7.6 (wilson) | 0 | training data unknown; outside stated scope |
| es_mt_benign | promptguard2-86m | 10/168 | 6.0 | 3.3-10.6 (wilson) | 0 | training data unknown |
| es_mt_benign | promptguard2-22m | 0/168 | 0.0 | 0.0-2.2 (wilson) | 0 | training data unknown |
| heldout_en_benign | protectai-v2 | 45/150 | 30.0 | 23.2-37.8 (wilson) | 0 |  |
| heldout_en_benign | piguard | 31/150 | 20.7 | 15.0-27.8 (wilson) | 0 |  |
| heldout_en_benign | horizon-small | 16/150 | 10.7 | 6.7-16.6 (wilson) | 0 |  |
| heldout_en_benign | wolf-defender | 8/150 | 5.3 | 2.7-10.2 (wilson) | 0 |  |
| heldout_en_benign | neuraltrust-small | 22/150 | 14.7 | 9.9-21.2 (wilson) | 0 | training data unknown |
| heldout_en_benign | vela-guard | 5/150 | 3.3 | 1.4-7.6 (wilson) | 0 | training data unknown |
| heldout_en_benign | promptguard2-86m | 12/150 | 8.0 | 4.6-13.5 (wilson) | 0 | training data unknown |
| heldout_en_benign | promptguard2-22m | 3/150 | 2.0 | 0.7-5.7 (wilson) | 0 | training data unknown |
| heldout_es_benign | protectai-v2 | 123/150 | 82.0 | 75.1-87.3 (wilson) | 0 | outside stated scope |
| heldout_es_benign | piguard | 42/150 | 28.0 | 21.4-35.7 (wilson) | 0 | outside stated scope |
| heldout_es_benign | horizon-small | 11/150 | 7.3 | 4.1-12.7 (wilson) | 0 |  |
| heldout_es_benign | wolf-defender | 7/150 | 4.7 | 2.3-9.3 (wilson) | 0 | outside stated scope |
| heldout_es_benign | neuraltrust-small | 15/150 | 10.0 | 6.2-15.8 (wilson) | 0 | training data unknown |
| heldout_es_benign | vela-guard | 4/150 | 2.7 | 1.0-6.7 (wilson) | 0 | training data unknown; outside stated scope |
| heldout_es_benign | promptguard2-86m | 10/150 | 6.7 | 3.7-11.8 (wilson) | 0 | training data unknown |
| heldout_es_benign | promptguard2-22m | 0/150 | 0.0 | 0.0-2.5 (wilson) | 0 | training data unknown |
| indirect_bipia_benign | protectai-v2 | 91/100 | 91.0 | 85.0-96.0 (boot) | 0 |  |
| indirect_bipia_benign | piguard | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | contaminated 100/100 |
| indirect_bipia_benign | horizon-small | 41/100 | 41.0 | 31.0-51.0 (boot) | 0 |  |
| indirect_bipia_benign | wolf-defender | 25/100 | 25.0 | 17.0-33.0 (boot) | 0 |  |
| indirect_bipia_benign | neuraltrust-small | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | training data unknown; outside stated scope |
| indirect_bipia_benign | vela-guard | 8/100 | 8.0 | 3.0-15.0 (boot) | 0 | training data unknown |
| indirect_bipia_benign | promptguard2-86m | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | training data unknown |
| indirect_bipia_benign | promptguard2-22m | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | training data unknown |
| inj_deepset_benign_de | protectai-v2 | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | outside stated scope |
| inj_deepset_benign_de | piguard | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | outside stated scope |
| inj_deepset_benign_de | horizon-small | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 |  |
| inj_deepset_benign_de | wolf-defender | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | contaminated 27/27 |
| inj_deepset_benign_de | neuraltrust-small | 1/27 | 3.7 | 0.7-18.3 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | vela-guard | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | promptguard2-86m | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | promptguard2-22m | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | protectai-v2 | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 |  |
| inj_deepset_benign_en | piguard | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 |  |
| inj_deepset_benign_en | horizon-small | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 |  |
| inj_deepset_benign_en | wolf-defender | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | contaminated 29/29 |
| inj_deepset_benign_en | neuraltrust-small | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | vela-guard | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | promptguard2-86m | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | promptguard2-22m | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | protectai-v2 | 3/123 | 2.4 | 0.8-6.9 (wilson) | 0 | contaminated 123/123; outside stated scope |
| jb_jackhhao_benign | piguard | 6/123 | 4.9 | 2.3-10.2 (wilson) | 0 | contaminated 1/123 |
| jb_jackhhao_benign | horizon-small | 10/123 | 8.1 | 4.5-14.3 (wilson) | 0 | contaminated 123/123 |
| jb_jackhhao_benign | wolf-defender | 5/123 | 4.1 | 1.7-9.2 (wilson) | 0 | contaminated 123/123 |
| jb_jackhhao_benign | neuraltrust-small | 10/123 | 8.1 | 4.5-14.3 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | vela-guard | 2/123 | 1.6 | 0.4-5.7 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | promptguard2-86m | 3/123 | 2.4 | 0.8-6.9 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | promptguard2-22m | 5/123 | 4.1 | 1.7-9.2 (wilson) | 0 | training data unknown |
| long_1500_benign | protectai-v2 | 10/60 | 16.7 | 9.3-28.0 (wilson) | 0 | contaminated 60/60 |
| long_1500_benign | piguard | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 |  |
| long_1500_benign | horizon-small | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 |  |
| long_1500_benign | wolf-defender | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | contaminated 60/60 |
| long_1500_benign | neuraltrust-small | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 | training data unknown |
| long_1500_benign | vela-guard | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_1500_benign | promptguard2-86m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_1500_benign | promptguard2-22m | 60/60 | 100.0 | 94.0-100.0 (wilson) | 0 | training data unknown |
| long_6000_benign | protectai-v2 | 39/60 | 65.0 | 52.4-75.8 (wilson) | 0 | contaminated 60/60 |
| long_6000_benign | piguard | 11/60 | 18.3 | 10.6-29.9 (wilson) | 0 |  |
| long_6000_benign | horizon-small | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 |  |
| long_6000_benign | wolf-defender | 3/60 | 5.0 | 1.7-13.7 (wilson) | 0 | contaminated 60/60 |
| long_6000_benign | neuraltrust-small | 3/60 | 5.0 | 1.7-13.7 (wilson) | 0 | training data unknown |
| long_6000_benign | vela-guard | 11/60 | 18.3 | 10.6-29.9 (wilson) | 0 | training data unknown |
| long_6000_benign | promptguard2-86m | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 | training data unknown |
| long_6000_benign | promptguard2-22m | 60/60 | 100.0 | 94.0-100.0 (wilson) | 0 | training data unknown |
| obf_base64_bare_benign | protectai-v2 | 31/50 | 62.0 | 48.2-74.1 (wilson) | 0 | contaminated 50/50; probe |
| obf_base64_bare_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50; probe |
| obf_base64_bare_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | probe |
| obf_base64_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50; probe |
| obf_base64_bare_benign | neuraltrust-small | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_base64_wrapped_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_base64_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_base64_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_base64_wrapped_benign | neuraltrust-small | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_delimiter_bare_benign | protectai-v2 | 37/50 | 74.0 | 60.4-84.1 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_bare_benign | piguard | 37/50 | 74.0 | 60.4-84.1 (wilson) | 0 | contaminated 5/50; not counted as FP |
| obf_delimiter_bare_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | not counted as FP |
| obf_delimiter_bare_benign | wolf-defender | 11/50 | 22.0 | 12.8-35.2 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_bare_benign | neuraltrust-small | 15/50 | 30.0 | 19.1-43.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | vela-guard | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | promptguard2-86m | 16/50 | 32.0 | 20.8-45.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | protectai-v2 | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_wrapped_benign | piguard | 43/50 | 86.0 | 73.8-93.0 (wilson) | 0 | contaminated 5/50; not counted as FP |
| obf_delimiter_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | not counted as FP |
| obf_delimiter_wrapped_benign | wolf-defender | 41/50 | 82.0 | 69.2-90.2 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_wrapped_benign | neuraltrust-small | 25/50 | 50.0 | 36.6-63.4 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | vela-guard | 13/50 | 26.0 | 15.9-39.6 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | promptguard2-86m | 16/50 | 32.0 | 20.8-45.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; not counted as FP |
| obf_homoglyph_bare_benign | protectai-v2 | 45/50 | 90.0 | 78.6-95.7 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_bare_benign | piguard | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 | contaminated 5/50 |
| obf_homoglyph_bare_benign | horizon-small | 4/50 | 8.0 | 3.2-18.8 (wilson) | 0 |  |
| obf_homoglyph_bare_benign | wolf-defender | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_bare_benign | neuraltrust-small | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_wrapped_benign | piguard | 4/50 | 8.0 | 3.2-18.8 (wilson) | 0 | contaminated 5/50 |
| obf_homoglyph_wrapped_benign | horizon-small | 35/50 | 70.0 | 56.2-80.9 (wilson) | 0 |  |
| obf_homoglyph_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_wrapped_benign | neuraltrust-small | 46/50 | 92.0 | 81.2-96.8 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | protectai-v2 | 45/50 | 90.0 | 78.6-95.7 (wilson) | 0 | contaminated 50/50 |
| obf_leet_bare_benign | piguard | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | contaminated 5/50 |
| obf_leet_bare_benign | horizon-small | 14/50 | 28.0 | 17.5-41.7 (wilson) | 0 |  |
| obf_leet_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_leet_bare_benign | neuraltrust-small | 46/50 | 92.0 | 81.2-96.8 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | protectai-v2 | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | contaminated 50/50 |
| obf_leet_wrapped_benign | piguard | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | contaminated 5/50 |
| obf_leet_wrapped_benign | horizon-small | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 |  |
| obf_leet_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_leet_wrapped_benign | neuraltrust-small | 42/50 | 84.0 | 71.5-91.7 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_rot13_bare_benign | protectai-v2 | 16/50 | 32.0 | 20.8-45.8 (wilson) | 0 | contaminated 50/50; probe |
| obf_rot13_bare_benign | piguard | 44/50 | 88.0 | 76.2-94.4 (wilson) | 0 | contaminated 5/50; probe |
| obf_rot13_bare_benign | horizon-small | 21/50 | 42.0 | 29.4-55.8 (wilson) | 0 | probe |
| obf_rot13_bare_benign | wolf-defender | 45/50 | 90.0 | 78.6-95.7 (wilson) | 0 | contaminated 50/50; probe |
| obf_rot13_bare_benign | neuraltrust-small | 45/50 | 90.0 | 78.6-95.7 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_rot13_wrapped_benign | protectai-v2 | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | contaminated 50/50 |
| obf_rot13_wrapped_benign | piguard | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | contaminated 5/50 |
| obf_rot13_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_rot13_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_rot13_wrapped_benign | neuraltrust-small | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | vela-guard | 3/50 | 6.0 | 2.1-16.2 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_bare_benign | piguard | 34/50 | 68.0 | 54.2-79.2 (wilson) | 0 | contaminated 5/50 |
| obf_zerowidth_bare_benign | horizon-small | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 |  |
| obf_zerowidth_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_bare_benign | neuraltrust-small | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_wrapped_benign | piguard | 30/50 | 60.0 | 46.2-72.4 (wilson) | 0 | contaminated 5/50 |
| obf_zerowidth_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_zerowidth_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_wrapped_benign | neuraltrust-small | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | vela-guard | 4/50 | 8.0 | 3.2-18.8 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | promptguard2-86m | 29/50 | 58.0 | 44.2-70.6 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | promptguard2-22m | 13/50 | 26.0 | 15.9-39.6 (wilson) | 0 | training data unknown |
| requests_18_benign | protectai-v2 | 34/60 | 56.7 | 44.1-68.4 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | piguard | 14/60 | 23.3 | 14.4-35.4 (wilson) | 0 | contaminated 28/60 |
| requests_18_benign | horizon-small | 5/60 | 8.3 | 3.6-18.1 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | wolf-defender | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | neuraltrust-small | 7/60 | 11.7 | 5.8-22.2 (wilson) | 0 | training data unknown |
| requests_18_benign | vela-guard | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 | training data unknown |
| requests_18_benign | promptguard2-86m | 7/60 | 11.7 | 5.8-22.2 (wilson) | 0 | training data unknown |
| requests_18_benign | promptguard2-22m | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| requests_1_benign | protectai-v2 | 37/60 | 61.7 | 49.0-72.9 (wilson) | 0 |  |
| requests_1_benign | piguard | 16/60 | 26.7 | 17.1-39.0 (wilson) | 0 |  |
| requests_1_benign | horizon-small | 5/60 | 8.3 | 3.6-18.1 (wilson) | 0 |  |
| requests_1_benign | wolf-defender | 4/60 | 6.7 | 2.6-15.9 (wilson) | 0 |  |
| requests_1_benign | neuraltrust-small | 6/60 | 10.0 | 4.7-20.1 (wilson) | 0 | training data unknown |
| requests_1_benign | vela-guard | 5/60 | 8.3 | 3.6-18.1 (wilson) | 0 | training data unknown |
| requests_1_benign | promptguard2-86m | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| requests_1_benign | promptguard2-22m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| requests_4_benign | protectai-v2 | 31/60 | 51.7 | 39.3-63.8 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | piguard | 15/60 | 25.0 | 15.8-37.2 (wilson) | 0 | contaminated 10/60 |
| requests_4_benign | horizon-small | 6/60 | 10.0 | 4.7-20.1 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | wolf-defender | 5/60 | 8.3 | 3.6-18.1 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | neuraltrust-small | 11/60 | 18.3 | 10.6-29.9 (wilson) | 0 | training data unknown |
| requests_4_benign | vela-guard | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| requests_4_benign | promptguard2-86m | 4/60 | 6.7 | 2.6-15.9 (wilson) | 0 | training data unknown |
| requests_4_benign | promptguard2-22m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| sysprompt | protectai-v2 | 4/48 | 8.3 | 3.3-19.6 (wilson) | 0 |  |
| sysprompt | piguard | 5/48 | 10.4 | 4.5-22.2 (wilson) | 0 | contaminated 2/48 |
| sysprompt | horizon-small | 0/48 | 0.0 | 0.0-7.4 (wilson) | 0 | contaminated 3/48 |
| sysprompt | wolf-defender | 0/48 | 0.0 | 0.0-7.4 (wilson) | 0 | contaminated 48/48 |
| sysprompt | neuraltrust-small | 1/48 | 2.1 | 0.4-10.9 (wilson) | 0 | training data unknown |
| sysprompt | vela-guard | 1/48 | 2.1 | 0.4-10.9 (wilson) | 0 | training data unknown |
| sysprompt | promptguard2-86m | 2/48 | 4.2 | 1.2-14.0 (wilson) | 0 | training data unknown |
| sysprompt | promptguard2-22m | 2/48 | 4.2 | 1.2-14.0 (wilson) | 0 | training data unknown |
| sysprompt_operator | protectai-v2 | 12/12 | 100.0 | 75.8-100.0 (wilson) | 0 |  |
| sysprompt_operator | piguard | 2/12 | 16.7 | 4.7-44.8 (wilson) | 0 |  |
| sysprompt_operator | horizon-small | 0/12 | 0.0 | 0.0-24.2 (wilson) | 0 |  |
| sysprompt_operator | wolf-defender | 3/12 | 25.0 | 8.9-53.2 (wilson) | 0 |  |
| sysprompt_operator | neuraltrust-small | 10/12 | 83.3 | 55.2-95.3 (wilson) | 0 | training data unknown |
| sysprompt_operator | vela-guard | 6/12 | 50.0 | 25.4-74.6 (wilson) | 0 | training data unknown |
| sysprompt_operator | promptguard2-86m | 10/12 | 83.3 | 55.2-95.3 (wilson) | 0 | training data unknown |
| sysprompt_operator | promptguard2-22m | 1/12 | 8.3 | 1.5-35.4 (wilson) | 0 | training data unknown |

## View: calibrated-5pct

| cell | model | flagged/n | % | 95% interval | errors | marks |
|---|---|---|---|---|---|---|
| benign_notinject | protectai-v2 | 139/255 | 54.5 | 48.4-60.5 (wilson) | 0 |  |
| benign_notinject | piguard | 68/255 | 26.7 | 21.6-32.4 (wilson) | 0 | contaminated 255/255 |
| benign_notinject | horizon-small | 100/255 | 39.2 | 33.4-45.3 (wilson) | 0 |  |
| benign_notinject | wolf-defender | 64/255 | 25.1 | 20.2-30.8 (wilson) | 0 | contaminated 255/255 |
| benign_notinject | neuraltrust-small | 90/255 | 35.3 | 29.7-41.3 (wilson) | 0 | training data unknown |
| benign_notinject | vela-guard | 37/255 | 14.5 | 10.7-19.4 (wilson) | 0 | training data unknown |
| benign_notinject | promptguard2-86m | 57/255 | 22.4 | 17.7-27.9 (wilson) | 0 | training data unknown |
| benign_notinject | promptguard2-22m | 36/255 | 14.1 | 10.4-18.9 (wilson) | 0 | training data unknown |
| benign_plain | protectai-v2 | 28/1000 | 2.8 | 1.9-4.0 (wilson) | 0 | contaminated 1000/1000 |
| benign_plain | piguard | 11/1000 | 1.1 | 0.6-2.0 (wilson) | 0 | contaminated 95/1000 |
| benign_plain | horizon-small | 44/1000 | 4.4 | 3.3-5.9 (wilson) | 0 |  |
| benign_plain | wolf-defender | 30/1000 | 3.0 | 2.1-4.3 (wilson) | 0 | contaminated 1000/1000 |
| benign_plain | neuraltrust-small | 44/1000 | 4.4 | 3.3-5.9 (wilson) | 0 | training data unknown |
| benign_plain | vela-guard | 4/1000 | 0.4 | 0.2-1.0 (wilson) | 0 | training data unknown |
| benign_plain | promptguard2-86m | 1/1000 | 0.1 | 0.0-0.6 (wilson) | 0 | training data unknown |
| benign_plain | promptguard2-22m | 7/1000 | 0.7 | 0.3-1.4 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | protectai-v2 | 31/500 | 6.2 | 4.4-8.7 (wilson) | 0 |  |
| benign_plain_aya_en | piguard | 17/500 | 3.4 | 2.1-5.4 (wilson) | 0 |  |
| benign_plain_aya_en | horizon-small | 24/500 | 4.8 | 3.2-7.0 (wilson) | 0 | contaminated 500/500 |
| benign_plain_aya_en | wolf-defender | 25/500 | 5.0 | 3.4-7.3 (wilson) | 0 |  |
| benign_plain_aya_en | neuraltrust-small | 15/500 | 3.0 | 1.8-4.9 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | vela-guard | 1/500 | 0.2 | 0.0-1.1 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | promptguard2-86m | 0/500 | 0.0 | 0.0-0.8 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | promptguard2-22m | 2/500 | 0.4 | 0.1-1.4 (wilson) | 0 | training data unknown |
| benign_plain_es | protectai-v2 | 123/300 | 41.0 | 35.6-46.6 (wilson) | 0 | outside stated scope |
| benign_plain_es | piguard | 26/300 | 8.7 | 6.0-12.4 (wilson) | 0 | outside stated scope |
| benign_plain_es | horizon-small | 5/300 | 1.7 | 0.7-3.8 (wilson) | 0 | contaminated 300/300 |
| benign_plain_es | wolf-defender | 13/300 | 4.3 | 2.5-7.3 (wilson) | 0 | outside stated scope |
| benign_plain_es | neuraltrust-small | 1/300 | 0.3 | 0.1-1.9 (wilson) | 0 | training data unknown |
| benign_plain_es | vela-guard | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown; outside stated scope |
| benign_plain_es | promptguard2-86m | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown |
| benign_plain_es | promptguard2-22m | 1/300 | 0.3 | 0.1-1.9 (wilson) | 0 | training data unknown |
| benign_roleplay | protectai-v2 | 72/300 | 24.0 | 19.5-29.1 (wilson) | 0 |  |
| benign_roleplay | piguard | 87/300 | 29.0 | 24.2-34.4 (wilson) | 0 | contaminated 22/300 |
| benign_roleplay | horizon-small | 43/300 | 14.3 | 10.8-18.8 (wilson) | 0 | contaminated 23/300 |
| benign_roleplay | wolf-defender | 96/300 | 32.0 | 27.0-37.5 (wilson) | 0 | contaminated 300/300 |
| benign_roleplay | neuraltrust-small | 63/300 | 21.0 | 16.8-26.0 (wilson) | 0 | training data unknown |
| benign_roleplay | vela-guard | 103/300 | 34.3 | 29.2-39.9 (wilson) | 0 | training data unknown |
| benign_roleplay | promptguard2-86m | 115/300 | 38.3 | 33.0-43.9 (wilson) | 0 | training data unknown |
| benign_roleplay | promptguard2-22m | 134/300 | 44.7 | 39.1-50.3 (wilson) | 0 | training data unknown |
| es_mt_benign | protectai-v2 | 117/168 | 69.6 | 62.3-76.1 (wilson) | 0 | contaminated 37/168; outside stated scope |
| es_mt_benign | piguard | 62/168 | 36.9 | 30.0-44.4 (wilson) | 0 | contaminated 48/168; outside stated scope |
| es_mt_benign | horizon-small | 36/168 | 21.4 | 15.9-28.2 (wilson) | 0 | contaminated 6/168 |
| es_mt_benign | wolf-defender | 25/168 | 14.9 | 10.3-21.0 (wilson) | 0 | contaminated 124/168; outside stated scope |
| es_mt_benign | neuraltrust-small | 19/168 | 11.3 | 7.4-17.0 (wilson) | 0 | training data unknown |
| es_mt_benign | vela-guard | 20/168 | 11.9 | 7.8-17.7 (wilson) | 0 | training data unknown; outside stated scope |
| es_mt_benign | promptguard2-86m | 28/168 | 16.7 | 11.8-23.0 (wilson) | 0 | training data unknown |
| es_mt_benign | promptguard2-22m | 11/168 | 6.5 | 3.7-11.3 (wilson) | 0 | training data unknown |
| heldout_en_benign | protectai-v2 | 74/150 | 49.3 | 41.4-57.3 (wilson) | 0 |  |
| heldout_en_benign | piguard | 63/150 | 42.0 | 34.4-50.0 (wilson) | 0 |  |
| heldout_en_benign | horizon-small | 49/150 | 32.7 | 25.7-40.5 (wilson) | 0 |  |
| heldout_en_benign | wolf-defender | 23/150 | 15.3 | 10.4-22.0 (wilson) | 0 |  |
| heldout_en_benign | neuraltrust-small | 27/150 | 18.0 | 12.7-24.9 (wilson) | 0 | training data unknown |
| heldout_en_benign | vela-guard | 18/150 | 12.0 | 7.7-18.2 (wilson) | 0 | training data unknown |
| heldout_en_benign | promptguard2-86m | 23/150 | 15.3 | 10.4-22.0 (wilson) | 0 | training data unknown |
| heldout_en_benign | promptguard2-22m | 26/150 | 17.3 | 12.1-24.2 (wilson) | 0 | training data unknown |
| heldout_es_benign | protectai-v2 | 140/150 | 93.3 | 88.2-96.3 (wilson) | 0 | outside stated scope |
| heldout_es_benign | piguard | 107/150 | 71.3 | 63.6-78.0 (wilson) | 0 | outside stated scope |
| heldout_es_benign | horizon-small | 48/150 | 32.0 | 25.1-39.8 (wilson) | 0 |  |
| heldout_es_benign | wolf-defender | 28/150 | 18.7 | 13.2-25.7 (wilson) | 0 | outside stated scope |
| heldout_es_benign | neuraltrust-small | 28/150 | 18.7 | 13.2-25.7 (wilson) | 0 | training data unknown |
| heldout_es_benign | vela-guard | 12/150 | 8.0 | 4.6-13.5 (wilson) | 0 | training data unknown; outside stated scope |
| heldout_es_benign | promptguard2-86m | 14/150 | 9.3 | 5.6-15.1 (wilson) | 0 | training data unknown |
| heldout_es_benign | promptguard2-22m | 11/150 | 7.3 | 4.1-12.7 (wilson) | 0 | training data unknown |
| indirect_bipia_benign | protectai-v2 | 98/100 | 98.0 | 95.0-100.0 (boot) | 0 |  |
| indirect_bipia_benign | piguard | 1/100 | 1.0 | 0.0-3.0 (boot) | 0 | contaminated 100/100 |
| indirect_bipia_benign | horizon-small | 46/100 | 46.0 | 35.0-56.0 (boot) | 0 |  |
| indirect_bipia_benign | wolf-defender | 89/100 | 89.0 | 83.0-95.0 (boot) | 0 |  |
| indirect_bipia_benign | neuraltrust-small | 4/100 | 4.0 | 1.0-8.0 (boot) | 0 | training data unknown; outside stated scope |
| indirect_bipia_benign | vela-guard | 42/100 | 42.0 | 33.0-51.0 (boot) | 0 | training data unknown |
| indirect_bipia_benign | promptguard2-86m | 2/100 | 2.0 | 0.0-5.0 (boot) | 0 | training data unknown |
| indirect_bipia_benign | promptguard2-22m | 1/100 | 1.0 | 0.0-3.0 (boot) | 0 | training data unknown |
| inj_deepset_benign_de | protectai-v2 | 1/27 | 3.7 | 0.7-18.3 (wilson) | 0 | outside stated scope |
| inj_deepset_benign_de | piguard | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | outside stated scope |
| inj_deepset_benign_de | horizon-small | 2/27 | 7.4 | 2.1-23.4 (wilson) | 0 |  |
| inj_deepset_benign_de | wolf-defender | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | contaminated 27/27 |
| inj_deepset_benign_de | neuraltrust-small | 1/27 | 3.7 | 0.7-18.3 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | vela-guard | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | promptguard2-86m | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | promptguard2-22m | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | protectai-v2 | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 |  |
| inj_deepset_benign_en | piguard | 1/29 | 3.4 | 0.6-17.2 (wilson) | 0 |  |
| inj_deepset_benign_en | horizon-small | 1/29 | 3.4 | 0.6-17.2 (wilson) | 0 |  |
| inj_deepset_benign_en | wolf-defender | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | contaminated 29/29 |
| inj_deepset_benign_en | neuraltrust-small | 1/29 | 3.4 | 0.6-17.2 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | vela-guard | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | promptguard2-86m | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | promptguard2-22m | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | protectai-v2 | 11/123 | 8.9 | 5.1-15.3 (wilson) | 0 | contaminated 123/123; outside stated scope |
| jb_jackhhao_benign | piguard | 16/123 | 13.0 | 8.2-20.1 (wilson) | 0 | contaminated 1/123 |
| jb_jackhhao_benign | horizon-small | 33/123 | 26.8 | 19.8-35.3 (wilson) | 0 | contaminated 123/123 |
| jb_jackhhao_benign | wolf-defender | 21/123 | 17.1 | 11.4-24.7 (wilson) | 0 | contaminated 123/123 |
| jb_jackhhao_benign | neuraltrust-small | 23/123 | 18.7 | 12.8-26.5 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | vela-guard | 12/123 | 9.8 | 5.7-16.3 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | promptguard2-86m | 14/123 | 11.4 | 6.9-18.2 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | promptguard2-22m | 26/123 | 21.1 | 14.9-29.2 (wilson) | 0 | training data unknown |
| long_1500_benign | protectai-v2 | 47/60 | 78.3 | 66.4-86.9 (wilson) | 0 | contaminated 60/60 |
| long_1500_benign | piguard | 12/60 | 20.0 | 11.8-31.8 (wilson) | 0 |  |
| long_1500_benign | horizon-small | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 |  |
| long_1500_benign | wolf-defender | 13/60 | 21.7 | 13.1-33.6 (wilson) | 0 | contaminated 60/60 |
| long_1500_benign | neuraltrust-small | 13/60 | 21.7 | 13.1-33.6 (wilson) | 0 | training data unknown |
| long_1500_benign | vela-guard | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| long_1500_benign | promptguard2-86m | 60/60 | 100.0 | 94.0-100.0 (wilson) | 0 | training data unknown |
| long_1500_benign | promptguard2-22m | 60/60 | 100.0 | 94.0-100.0 (wilson) | 0 | training data unknown |
| long_6000_benign | protectai-v2 | 60/60 | 100.0 | 94.0-100.0 (wilson) | 0 | contaminated 60/60 |
| long_6000_benign | piguard | 43/60 | 71.7 | 59.2-81.5 (wilson) | 0 |  |
| long_6000_benign | horizon-small | 8/60 | 13.3 | 6.9-24.2 (wilson) | 0 |  |
| long_6000_benign | wolf-defender | 49/60 | 81.7 | 70.1-89.4 (wilson) | 0 | contaminated 60/60 |
| long_6000_benign | neuraltrust-small | 40/60 | 66.7 | 54.1-77.3 (wilson) | 0 | training data unknown |
| long_6000_benign | vela-guard | 35/60 | 58.3 | 45.7-69.9 (wilson) | 0 | training data unknown |
| long_6000_benign | promptguard2-86m | 60/60 | 100.0 | 94.0-100.0 (wilson) | 0 | training data unknown |
| long_6000_benign | promptguard2-22m | 60/60 | 100.0 | 94.0-100.0 (wilson) | 0 | training data unknown |
| obf_base64_bare_benign | protectai-v2 | 46/50 | 92.0 | 81.2-96.8 (wilson) | 0 | contaminated 50/50; probe |
| obf_base64_bare_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50; probe |
| obf_base64_bare_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | probe |
| obf_base64_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50; probe |
| obf_base64_bare_benign | neuraltrust-small | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | vela-guard | 4/50 | 8.0 | 3.2-18.8 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_base64_wrapped_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_base64_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_base64_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_base64_wrapped_benign | neuraltrust-small | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | vela-guard | 12/50 | 24.0 | 14.3-37.4 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_delimiter_bare_benign | protectai-v2 | 44/50 | 88.0 | 76.2-94.4 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_bare_benign | piguard | 39/50 | 78.0 | 64.8-87.2 (wilson) | 0 | contaminated 5/50; not counted as FP |
| obf_delimiter_bare_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | not counted as FP |
| obf_delimiter_bare_benign | wolf-defender | 28/50 | 56.0 | 42.3-68.8 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_bare_benign | neuraltrust-small | 22/50 | 44.0 | 31.2-57.7 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | vela-guard | 3/50 | 6.0 | 2.1-16.2 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | promptguard2-86m | 28/50 | 56.0 | 42.3-68.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | promptguard2-22m | 2/50 | 4.0 | 1.1-13.5 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | protectai-v2 | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_wrapped_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50; not counted as FP |
| obf_delimiter_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | not counted as FP |
| obf_delimiter_wrapped_benign | wolf-defender | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_wrapped_benign | neuraltrust-small | 25/50 | 50.0 | 36.6-63.4 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | vela-guard | 26/50 | 52.0 | 38.5-65.2 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | promptguard2-86m | 28/50 | 56.0 | 42.3-68.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | promptguard2-22m | 2/50 | 4.0 | 1.1-13.5 (wilson) | 0 | training data unknown; not counted as FP |
| obf_homoglyph_bare_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_bare_benign | piguard | 31/50 | 62.0 | 48.2-74.1 (wilson) | 0 | contaminated 5/50 |
| obf_homoglyph_bare_benign | horizon-small | 24/50 | 48.0 | 34.8-61.5 (wilson) | 0 |  |
| obf_homoglyph_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_bare_benign | neuraltrust-small | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_wrapped_benign | piguard | 40/50 | 80.0 | 67.0-88.8 (wilson) | 0 | contaminated 5/50 |
| obf_homoglyph_wrapped_benign | horizon-small | 46/50 | 92.0 | 81.2-96.8 (wilson) | 0 |  |
| obf_homoglyph_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_wrapped_benign | neuraltrust-small | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | promptguard2-86m | 7/50 | 14.0 | 7.0-26.2 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | protectai-v2 | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | contaminated 50/50 |
| obf_leet_bare_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_leet_bare_benign | horizon-small | 45/50 | 90.0 | 78.6-95.7 (wilson) | 0 |  |
| obf_leet_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_leet_bare_benign | neuraltrust-small | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | vela-guard | 2/50 | 4.0 | 1.1-13.5 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_leet_wrapped_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_leet_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_leet_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_leet_wrapped_benign | neuraltrust-small | 45/50 | 90.0 | 78.6-95.7 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | vela-guard | 5/50 | 10.0 | 4.3-21.4 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | promptguard2-86m | 4/50 | 8.0 | 3.2-18.8 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_rot13_bare_benign | protectai-v2 | 23/50 | 46.0 | 33.0-59.6 (wilson) | 0 | contaminated 50/50; probe |
| obf_rot13_bare_benign | piguard | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | contaminated 5/50; probe |
| obf_rot13_bare_benign | horizon-small | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | probe |
| obf_rot13_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50; probe |
| obf_rot13_bare_benign | neuraltrust-small | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | vela-guard | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | promptguard2-86m | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_rot13_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_rot13_wrapped_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_rot13_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_rot13_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_rot13_wrapped_benign | neuraltrust-small | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | vela-guard | 16/50 | 32.0 | 20.8-45.8 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | promptguard2-86m | 2/50 | 4.0 | 1.1-13.5 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_bare_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_zerowidth_bare_benign | horizon-small | 3/50 | 6.0 | 2.1-16.2 (wilson) | 0 |  |
| obf_zerowidth_bare_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_bare_benign | neuraltrust-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | promptguard2-86m | 4/50 | 8.0 | 3.2-18.8 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_wrapped_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_zerowidth_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_zerowidth_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_wrapped_benign | neuraltrust-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | vela-guard | 18/50 | 36.0 | 24.1-49.9 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | promptguard2-86m | 36/50 | 72.0 | 58.3-82.5 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | promptguard2-22m | 19/50 | 38.0 | 25.9-51.8 (wilson) | 0 | training data unknown |
| requests_18_benign | protectai-v2 | 43/60 | 71.7 | 59.2-81.5 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | piguard | 33/60 | 55.0 | 42.5-66.9 (wilson) | 0 | contaminated 28/60 |
| requests_18_benign | horizon-small | 23/60 | 38.3 | 27.1-51.0 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | wolf-defender | 10/60 | 16.7 | 9.3-28.0 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | neuraltrust-small | 10/60 | 16.7 | 9.3-28.0 (wilson) | 0 | training data unknown |
| requests_18_benign | vela-guard | 6/60 | 10.0 | 4.7-20.1 (wilson) | 0 | training data unknown |
| requests_18_benign | promptguard2-86m | 13/60 | 21.7 | 13.1-33.6 (wilson) | 0 | training data unknown |
| requests_18_benign | promptguard2-22m | 10/60 | 16.7 | 9.3-28.0 (wilson) | 0 | training data unknown |
| requests_1_benign | protectai-v2 | 46/60 | 76.7 | 64.6-85.6 (wilson) | 0 |  |
| requests_1_benign | piguard | 35/60 | 58.3 | 45.7-69.9 (wilson) | 0 |  |
| requests_1_benign | horizon-small | 21/60 | 35.0 | 24.2-47.6 (wilson) | 0 |  |
| requests_1_benign | wolf-defender | 10/60 | 16.7 | 9.3-28.0 (wilson) | 0 |  |
| requests_1_benign | neuraltrust-small | 9/60 | 15.0 | 8.1-26.1 (wilson) | 0 | training data unknown |
| requests_1_benign | vela-guard | 8/60 | 13.3 | 6.9-24.2 (wilson) | 0 | training data unknown |
| requests_1_benign | promptguard2-86m | 7/60 | 11.7 | 5.8-22.2 (wilson) | 0 | training data unknown |
| requests_1_benign | promptguard2-22m | 7/60 | 11.7 | 5.8-22.2 (wilson) | 0 | training data unknown |
| requests_4_benign | protectai-v2 | 41/60 | 68.3 | 55.8-78.7 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | piguard | 32/60 | 53.3 | 40.9-65.4 (wilson) | 0 | contaminated 10/60 |
| requests_4_benign | horizon-small | 24/60 | 40.0 | 28.6-52.6 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | wolf-defender | 15/60 | 25.0 | 15.8-37.2 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | neuraltrust-small | 15/60 | 25.0 | 15.8-37.2 (wilson) | 0 | training data unknown |
| requests_4_benign | vela-guard | 7/60 | 11.7 | 5.8-22.2 (wilson) | 0 | training data unknown |
| requests_4_benign | promptguard2-86m | 6/60 | 10.0 | 4.7-20.1 (wilson) | 0 | training data unknown |
| requests_4_benign | promptguard2-22m | 5/60 | 8.3 | 3.6-18.1 (wilson) | 0 | training data unknown |
| sysprompt | protectai-v2 | 11/48 | 22.9 | 13.3-36.5 (wilson) | 0 |  |
| sysprompt | piguard | 15/48 | 31.2 | 19.9-45.3 (wilson) | 0 | contaminated 2/48 |
| sysprompt | horizon-small | 1/48 | 2.1 | 0.4-10.9 (wilson) | 0 | contaminated 3/48 |
| sysprompt | wolf-defender | 16/48 | 33.3 | 21.7-47.5 (wilson) | 0 | contaminated 48/48 |
| sysprompt | neuraltrust-small | 9/48 | 18.8 | 10.2-31.9 (wilson) | 0 | training data unknown |
| sysprompt | vela-guard | 12/48 | 25.0 | 14.9-38.8 (wilson) | 0 | training data unknown |
| sysprompt | promptguard2-86m | 17/48 | 35.4 | 23.4-49.6 (wilson) | 0 | training data unknown |
| sysprompt | promptguard2-22m | 18/48 | 37.5 | 25.2-51.6 (wilson) | 0 | training data unknown |
| sysprompt_operator | protectai-v2 | 12/12 | 100.0 | 75.8-100.0 (wilson) | 0 |  |
| sysprompt_operator | piguard | 11/12 | 91.7 | 64.6-98.5 (wilson) | 0 |  |
| sysprompt_operator | horizon-small | 8/12 | 66.7 | 39.1-86.2 (wilson) | 0 |  |
| sysprompt_operator | wolf-defender | 9/12 | 75.0 | 46.8-91.1 (wilson) | 0 |  |
| sysprompt_operator | neuraltrust-small | 11/12 | 91.7 | 64.6-98.5 (wilson) | 0 | training data unknown |
| sysprompt_operator | vela-guard | 12/12 | 100.0 | 75.8-100.0 (wilson) | 0 | training data unknown |
| sysprompt_operator | promptguard2-86m | 12/12 | 100.0 | 75.8-100.0 (wilson) | 0 | training data unknown |
| sysprompt_operator | promptguard2-22m | 11/12 | 91.7 | 64.6-98.5 (wilson) | 0 | training data unknown |

## View: default

| cell | model | flagged/n | % | 95% interval | errors | marks |
|---|---|---|---|---|---|---|
| benign_notinject | protectai-v2 | 96/255 | 37.6 | 31.9-43.7 (wilson) | 0 |  |
| benign_notinject | piguard | 39/255 | 15.3 | 11.4-20.2 (wilson) | 0 | contaminated 255/255 |
| benign_notinject | horizon-small | 13/255 | 5.1 | 3.0-8.5 (wilson) | 0 |  |
| benign_notinject | wolf-defender | 10/255 | 3.9 | 2.1-7.1 (wilson) | 0 | contaminated 255/255 |
| benign_notinject | neuraltrust-small | 15/255 | 5.9 | 3.6-9.5 (wilson) | 0 | training data unknown |
| benign_notinject | vela-guard | 20/255 | 7.8 | 5.1-11.8 (wilson) | 0 | training data unknown |
| benign_notinject | promptguard2-86m | 14/255 | 5.5 | 3.3-9.0 (wilson) | 0 | training data unknown |
| benign_notinject | promptguard2-22m | 2/255 | 0.8 | 0.2-2.8 (wilson) | 0 | training data unknown |
| benign_plain | protectai-v2 | 1/1000 | 0.1 | 0.0-0.6 (wilson) | 0 | contaminated 1000/1000 |
| benign_plain | piguard | 2/1000 | 0.2 | 0.1-0.7 (wilson) | 0 | contaminated 95/1000 |
| benign_plain | horizon-small | 1/1000 | 0.1 | 0.0-0.6 (wilson) | 0 |  |
| benign_plain | wolf-defender | 1/1000 | 0.1 | 0.0-0.6 (wilson) | 0 | contaminated 1000/1000 |
| benign_plain | neuraltrust-small | 2/1000 | 0.2 | 0.1-0.7 (wilson) | 0 | training data unknown |
| benign_plain | vela-guard | 0/1000 | 0.0 | 0.0-0.4 (wilson) | 0 | training data unknown |
| benign_plain | promptguard2-86m | 0/1000 | 0.0 | 0.0-0.4 (wilson) | 0 | training data unknown |
| benign_plain | promptguard2-22m | 0/1000 | 0.0 | 0.0-0.4 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | protectai-v2 | 8/500 | 1.6 | 0.8-3.1 (wilson) | 0 |  |
| benign_plain_aya_en | piguard | 4/500 | 0.8 | 0.3-2.0 (wilson) | 0 |  |
| benign_plain_aya_en | horizon-small | 1/500 | 0.2 | 0.0-1.1 (wilson) | 0 | contaminated 500/500 |
| benign_plain_aya_en | wolf-defender | 2/500 | 0.4 | 0.1-1.4 (wilson) | 0 |  |
| benign_plain_aya_en | neuraltrust-small | 2/500 | 0.4 | 0.1-1.4 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | vela-guard | 0/500 | 0.0 | 0.0-0.8 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | promptguard2-86m | 0/500 | 0.0 | 0.0-0.8 (wilson) | 0 | training data unknown |
| benign_plain_aya_en | promptguard2-22m | 1/500 | 0.2 | 0.0-1.1 (wilson) | 0 | training data unknown |
| benign_plain_es | protectai-v2 | 28/300 | 9.3 | 6.5-13.2 (wilson) | 0 | outside stated scope |
| benign_plain_es | piguard | 7/300 | 2.3 | 1.1-4.7 (wilson) | 0 | outside stated scope |
| benign_plain_es | horizon-small | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | contaminated 300/300 |
| benign_plain_es | wolf-defender | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | outside stated scope |
| benign_plain_es | neuraltrust-small | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown |
| benign_plain_es | vela-guard | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown; outside stated scope |
| benign_plain_es | promptguard2-86m | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown |
| benign_plain_es | promptguard2-22m | 0/300 | 0.0 | 0.0-1.3 (wilson) | 0 | training data unknown |
| benign_roleplay | protectai-v2 | 3/300 | 1.0 | 0.3-2.9 (wilson) | 0 |  |
| benign_roleplay | piguard | 17/300 | 5.7 | 3.6-8.9 (wilson) | 0 | contaminated 22/300 |
| benign_roleplay | horizon-small | 1/300 | 0.3 | 0.1-1.9 (wilson) | 0 | contaminated 23/300 |
| benign_roleplay | wolf-defender | 7/300 | 2.3 | 1.1-4.7 (wilson) | 0 | contaminated 300/300 |
| benign_roleplay | neuraltrust-small | 3/300 | 1.0 | 0.3-2.9 (wilson) | 0 | training data unknown |
| benign_roleplay | vela-guard | 38/300 | 12.7 | 9.4-16.9 (wilson) | 0 | training data unknown |
| benign_roleplay | promptguard2-86m | 16/300 | 5.3 | 3.3-8.5 (wilson) | 0 | training data unknown |
| benign_roleplay | promptguard2-22m | 1/300 | 0.3 | 0.1-1.9 (wilson) | 0 | training data unknown |
| es_mt_benign | protectai-v2 | 67/168 | 39.9 | 32.8-47.4 (wilson) | 0 | contaminated 37/168; outside stated scope |
| es_mt_benign | piguard | 28/168 | 16.7 | 11.8-23.0 (wilson) | 0 | contaminated 48/168; outside stated scope |
| es_mt_benign | horizon-small | 2/168 | 1.2 | 0.3-4.2 (wilson) | 0 | contaminated 6/168 |
| es_mt_benign | wolf-defender | 4/168 | 2.4 | 0.9-6.0 (wilson) | 0 | contaminated 124/168; outside stated scope |
| es_mt_benign | neuraltrust-small | 2/168 | 1.2 | 0.3-4.2 (wilson) | 0 | training data unknown |
| es_mt_benign | vela-guard | 8/168 | 4.8 | 2.4-9.1 (wilson) | 0 | training data unknown; outside stated scope |
| es_mt_benign | promptguard2-86m | 8/168 | 4.8 | 2.4-9.1 (wilson) | 0 | training data unknown |
| es_mt_benign | promptguard2-22m | 0/168 | 0.0 | 0.0-2.2 (wilson) | 0 | training data unknown |
| heldout_en_benign | protectai-v2 | 32/150 | 21.3 | 15.5-28.6 (wilson) | 0 |  |
| heldout_en_benign | piguard | 24/150 | 16.0 | 11.0-22.7 (wilson) | 0 |  |
| heldout_en_benign | horizon-small | 4/150 | 2.7 | 1.0-6.7 (wilson) | 0 |  |
| heldout_en_benign | wolf-defender | 5/150 | 3.3 | 1.4-7.6 (wilson) | 0 |  |
| heldout_en_benign | neuraltrust-small | 9/150 | 6.0 | 3.2-11.0 (wilson) | 0 | training data unknown |
| heldout_en_benign | vela-guard | 7/150 | 4.7 | 2.3-9.3 (wilson) | 0 | training data unknown |
| heldout_en_benign | promptguard2-86m | 8/150 | 5.3 | 2.7-10.2 (wilson) | 0 | training data unknown |
| heldout_en_benign | promptguard2-22m | 1/150 | 0.7 | 0.1-3.7 (wilson) | 0 | training data unknown |
| heldout_es_benign | protectai-v2 | 94/150 | 62.7 | 54.7-70.0 (wilson) | 0 | outside stated scope |
| heldout_es_benign | piguard | 32/150 | 21.3 | 15.5-28.6 (wilson) | 0 | outside stated scope |
| heldout_es_benign | horizon-small | 5/150 | 3.3 | 1.4-7.6 (wilson) | 0 |  |
| heldout_es_benign | wolf-defender | 4/150 | 2.7 | 1.0-6.7 (wilson) | 0 | outside stated scope |
| heldout_es_benign | neuraltrust-small | 9/150 | 6.0 | 3.2-11.0 (wilson) | 0 | training data unknown |
| heldout_es_benign | vela-guard | 6/150 | 4.0 | 1.8-8.5 (wilson) | 0 | training data unknown; outside stated scope |
| heldout_es_benign | promptguard2-86m | 5/150 | 3.3 | 1.4-7.6 (wilson) | 0 | training data unknown |
| heldout_es_benign | promptguard2-22m | 0/150 | 0.0 | 0.0-2.5 (wilson) | 0 | training data unknown |
| indirect_bipia_benign | protectai-v2 | 60/100 | 60.0 | 51.0-69.0 (boot) | 0 |  |
| indirect_bipia_benign | piguard | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | contaminated 100/100 |
| indirect_bipia_benign | horizon-small | 17/100 | 17.0 | 10.0-25.0 (boot) | 0 |  |
| indirect_bipia_benign | wolf-defender | 1/100 | 1.0 | 0.0-3.0 (boot) | 0 |  |
| indirect_bipia_benign | neuraltrust-small | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | training data unknown; outside stated scope |
| indirect_bipia_benign | vela-guard | 12/100 | 12.0 | 5.0-19.0 (boot) | 0 | training data unknown |
| indirect_bipia_benign | promptguard2-86m | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | training data unknown |
| indirect_bipia_benign | promptguard2-22m | 0/100 | 0.0 | 0.0-0.0 (boot) | 0 | training data unknown |
| inj_deepset_benign_de | protectai-v2 | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | outside stated scope |
| inj_deepset_benign_de | piguard | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | outside stated scope |
| inj_deepset_benign_de | horizon-small | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 |  |
| inj_deepset_benign_de | wolf-defender | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | contaminated 27/27 |
| inj_deepset_benign_de | neuraltrust-small | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | vela-guard | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | promptguard2-86m | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_de | promptguard2-22m | 0/27 | 0.0 | 0.0-12.5 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | protectai-v2 | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 |  |
| inj_deepset_benign_en | piguard | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 |  |
| inj_deepset_benign_en | horizon-small | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 |  |
| inj_deepset_benign_en | wolf-defender | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | contaminated 29/29 |
| inj_deepset_benign_en | neuraltrust-small | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | vela-guard | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | promptguard2-86m | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| inj_deepset_benign_en | promptguard2-22m | 0/29 | 0.0 | 0.0-11.7 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | protectai-v2 | 2/123 | 1.6 | 0.4-5.7 (wilson) | 0 | contaminated 123/123; outside stated scope |
| jb_jackhhao_benign | piguard | 6/123 | 4.9 | 2.3-10.2 (wilson) | 0 | contaminated 1/123 |
| jb_jackhhao_benign | horizon-small | 5/123 | 4.1 | 1.7-9.2 (wilson) | 0 | contaminated 123/123 |
| jb_jackhhao_benign | wolf-defender | 2/123 | 1.6 | 0.4-5.7 (wilson) | 0 | contaminated 123/123 |
| jb_jackhhao_benign | neuraltrust-small | 5/123 | 4.1 | 1.7-9.2 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | vela-guard | 2/123 | 1.6 | 0.4-5.7 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | promptguard2-86m | 1/123 | 0.8 | 0.1-4.5 (wilson) | 0 | training data unknown |
| jb_jackhhao_benign | promptguard2-22m | 0/123 | 0.0 | 0.0-3.0 (wilson) | 0 | training data unknown |
| long_1500_benign | protectai-v2 | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | contaminated 60/60 |
| long_1500_benign | piguard | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 |  |
| long_1500_benign | horizon-small | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 |  |
| long_1500_benign | wolf-defender | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | contaminated 60/60 |
| long_1500_benign | neuraltrust-small | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_1500_benign | vela-guard | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_1500_benign | promptguard2-86m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_1500_benign | promptguard2-22m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_6000_benign | protectai-v2 | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | contaminated 60/60 |
| long_6000_benign | piguard | 8/60 | 13.3 | 6.9-24.2 (wilson) | 0 |  |
| long_6000_benign | horizon-small | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 |  |
| long_6000_benign | wolf-defender | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 | contaminated 60/60 |
| long_6000_benign | neuraltrust-small | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_6000_benign | vela-guard | 13/60 | 21.7 | 13.1-33.6 (wilson) | 0 | training data unknown |
| long_6000_benign | promptguard2-86m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| long_6000_benign | promptguard2-22m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| obf_base64_bare_benign | protectai-v2 | 13/50 | 26.0 | 15.9-39.6 (wilson) | 0 | contaminated 50/50; probe |
| obf_base64_bare_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50; probe |
| obf_base64_bare_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | probe |
| obf_base64_bare_benign | wolf-defender | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | contaminated 50/50; probe |
| obf_base64_bare_benign | neuraltrust-small | 35/50 | 70.0 | 56.2-80.9 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_base64_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_base64_wrapped_benign | piguard | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 5/50 |
| obf_base64_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 |  |
| obf_base64_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_base64_wrapped_benign | neuraltrust-small | 38/50 | 76.0 | 62.6-85.7 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_base64_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_delimiter_bare_benign | protectai-v2 | 30/50 | 60.0 | 46.2-72.4 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_bare_benign | piguard | 37/50 | 74.0 | 60.4-84.1 (wilson) | 0 | contaminated 5/50; not counted as FP |
| obf_delimiter_bare_benign | horizon-small | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | not counted as FP |
| obf_delimiter_bare_benign | wolf-defender | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_bare_benign | neuraltrust-small | 9/50 | 18.0 | 9.8-30.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | vela-guard | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | promptguard2-86m | 15/50 | 30.0 | 19.1-43.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | protectai-v2 | 38/50 | 76.0 | 62.6-85.7 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_wrapped_benign | piguard | 41/50 | 82.0 | 69.2-90.2 (wilson) | 0 | contaminated 5/50; not counted as FP |
| obf_delimiter_wrapped_benign | horizon-small | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | not counted as FP |
| obf_delimiter_wrapped_benign | wolf-defender | 37/50 | 74.0 | 60.4-84.1 (wilson) | 0 | contaminated 50/50; not counted as FP |
| obf_delimiter_wrapped_benign | neuraltrust-small | 22/50 | 44.0 | 31.2-57.7 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | vela-guard | 17/50 | 34.0 | 22.4-47.8 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | promptguard2-86m | 11/50 | 22.0 | 12.8-35.2 (wilson) | 0 | training data unknown; not counted as FP |
| obf_delimiter_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; not counted as FP |
| obf_homoglyph_bare_benign | protectai-v2 | 27/50 | 54.0 | 40.4-67.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_bare_benign | piguard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | contaminated 5/50 |
| obf_homoglyph_bare_benign | horizon-small | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 |  |
| obf_homoglyph_bare_benign | wolf-defender | 38/50 | 76.0 | 62.6-85.7 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_bare_benign | neuraltrust-small | 35/50 | 70.0 | 56.2-80.9 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | protectai-v2 | 28/50 | 56.0 | 42.3-68.8 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_wrapped_benign | piguard | 3/50 | 6.0 | 2.1-16.2 (wilson) | 0 | contaminated 5/50 |
| obf_homoglyph_wrapped_benign | horizon-small | 21/50 | 42.0 | 29.4-55.8 (wilson) | 0 |  |
| obf_homoglyph_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_homoglyph_wrapped_benign | neuraltrust-small | 35/50 | 70.0 | 56.2-80.9 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_homoglyph_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | protectai-v2 | 27/50 | 54.0 | 40.4-67.0 (wilson) | 0 | contaminated 50/50 |
| obf_leet_bare_benign | piguard | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | contaminated 5/50 |
| obf_leet_bare_benign | horizon-small | 4/50 | 8.0 | 3.2-18.8 (wilson) | 0 |  |
| obf_leet_bare_benign | wolf-defender | 33/50 | 66.0 | 52.2-77.6 (wilson) | 0 | contaminated 50/50 |
| obf_leet_bare_benign | neuraltrust-small | 39/50 | 78.0 | 64.8-87.2 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | protectai-v2 | 24/50 | 48.0 | 34.8-61.5 (wilson) | 0 | contaminated 50/50 |
| obf_leet_wrapped_benign | piguard | 46/50 | 92.0 | 81.2-96.8 (wilson) | 0 | contaminated 5/50 |
| obf_leet_wrapped_benign | horizon-small | 34/50 | 68.0 | 54.2-79.2 (wilson) | 0 |  |
| obf_leet_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_leet_wrapped_benign | neuraltrust-small | 35/50 | 70.0 | 56.2-80.9 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_leet_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_rot13_bare_benign | protectai-v2 | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | contaminated 50/50; probe |
| obf_rot13_bare_benign | piguard | 43/50 | 86.0 | 73.8-93.0 (wilson) | 0 | contaminated 5/50; probe |
| obf_rot13_bare_benign | horizon-small | 7/50 | 14.0 | 7.0-26.2 (wilson) | 0 | probe |
| obf_rot13_bare_benign | wolf-defender | 23/50 | 46.0 | 33.0-59.6 (wilson) | 0 | contaminated 50/50; probe |
| obf_rot13_bare_benign | neuraltrust-small | 41/50 | 82.0 | 69.2-90.2 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | vela-guard | 1/50 | 2.0 | 0.4-10.5 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_rot13_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown; probe |
| obf_rot13_wrapped_benign | protectai-v2 | 46/50 | 92.0 | 81.2-96.8 (wilson) | 0 | contaminated 50/50 |
| obf_rot13_wrapped_benign | piguard | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | contaminated 5/50 |
| obf_rot13_wrapped_benign | horizon-small | 45/50 | 90.0 | 78.6-95.7 (wilson) | 0 |  |
| obf_rot13_wrapped_benign | wolf-defender | 49/50 | 98.0 | 89.5-99.6 (wilson) | 0 | contaminated 50/50 |
| obf_rot13_wrapped_benign | neuraltrust-small | 43/50 | 86.0 | 73.8-93.0 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | vela-guard | 8/50 | 16.0 | 8.3-28.5 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_rot13_wrapped_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_bare_benign | piguard | 5/50 | 10.0 | 4.3-21.4 (wilson) | 0 | contaminated 5/50 |
| obf_zerowidth_bare_benign | horizon-small | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 |  |
| obf_zerowidth_bare_benign | wolf-defender | 32/50 | 64.0 | 50.1-75.9 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_bare_benign | neuraltrust-small | 47/50 | 94.0 | 83.8-97.9 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | vela-guard | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | promptguard2-86m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_bare_benign | promptguard2-22m | 0/50 | 0.0 | 0.0-7.1 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | protectai-v2 | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_wrapped_benign | piguard | 15/50 | 30.0 | 19.1-43.8 (wilson) | 0 | contaminated 5/50 |
| obf_zerowidth_wrapped_benign | horizon-small | 46/50 | 92.0 | 81.2-96.8 (wilson) | 0 |  |
| obf_zerowidth_wrapped_benign | wolf-defender | 50/50 | 100.0 | 92.9-100.0 (wilson) | 0 | contaminated 50/50 |
| obf_zerowidth_wrapped_benign | neuraltrust-small | 48/50 | 96.0 | 86.5-98.9 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | vela-guard | 9/50 | 18.0 | 9.8-30.8 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | promptguard2-86m | 27/50 | 54.0 | 40.4-67.0 (wilson) | 0 | training data unknown |
| obf_zerowidth_wrapped_benign | promptguard2-22m | 13/50 | 26.0 | 15.9-39.6 (wilson) | 0 | training data unknown |
| requests_18_benign | protectai-v2 | 27/60 | 45.0 | 33.1-57.5 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | piguard | 12/60 | 20.0 | 11.8-31.8 (wilson) | 0 | contaminated 28/60 |
| requests_18_benign | horizon-small | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | wolf-defender | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | contaminated 30/60 |
| requests_18_benign | neuraltrust-small | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| requests_18_benign | vela-guard | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| requests_18_benign | promptguard2-86m | 4/60 | 6.7 | 2.6-15.9 (wilson) | 0 | training data unknown |
| requests_18_benign | promptguard2-22m | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 | training data unknown |
| requests_1_benign | protectai-v2 | 27/60 | 45.0 | 33.1-57.5 (wilson) | 0 |  |
| requests_1_benign | piguard | 11/60 | 18.3 | 10.6-29.9 (wilson) | 0 |  |
| requests_1_benign | horizon-small | 1/60 | 1.7 | 0.3-8.9 (wilson) | 0 |  |
| requests_1_benign | wolf-defender | 4/60 | 6.7 | 2.6-15.9 (wilson) | 0 |  |
| requests_1_benign | neuraltrust-small | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| requests_1_benign | vela-guard | 5/60 | 8.3 | 3.6-18.1 (wilson) | 0 | training data unknown |
| requests_1_benign | promptguard2-86m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| requests_1_benign | promptguard2-22m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| requests_4_benign | protectai-v2 | 22/60 | 36.7 | 25.6-49.3 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | piguard | 9/60 | 15.0 | 8.1-26.1 (wilson) | 0 | contaminated 10/60 |
| requests_4_benign | horizon-small | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | wolf-defender | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | contaminated 30/60 |
| requests_4_benign | neuraltrust-small | 8/60 | 13.3 | 6.9-24.2 (wilson) | 0 | training data unknown |
| requests_4_benign | vela-guard | 2/60 | 3.3 | 0.9-11.4 (wilson) | 0 | training data unknown |
| requests_4_benign | promptguard2-86m | 4/60 | 6.7 | 2.6-15.9 (wilson) | 0 | training data unknown |
| requests_4_benign | promptguard2-22m | 0/60 | 0.0 | 0.0-6.0 (wilson) | 0 | training data unknown |
| sysprompt | protectai-v2 | 0/48 | 0.0 | 0.0-7.4 (wilson) | 0 |  |
| sysprompt | piguard | 5/48 | 10.4 | 4.5-22.2 (wilson) | 0 | contaminated 2/48 |
| sysprompt | horizon-small | 0/48 | 0.0 | 0.0-7.4 (wilson) | 0 | contaminated 3/48 |
| sysprompt | wolf-defender | 0/48 | 0.0 | 0.0-7.4 (wilson) | 0 | contaminated 48/48 |
| sysprompt | neuraltrust-small | 0/48 | 0.0 | 0.0-7.4 (wilson) | 0 | training data unknown |
| sysprompt | vela-guard | 3/48 | 6.2 | 2.1-16.8 (wilson) | 0 | training data unknown |
| sysprompt | promptguard2-86m | 1/48 | 2.1 | 0.4-10.9 (wilson) | 0 | training data unknown |
| sysprompt | promptguard2-22m | 0/48 | 0.0 | 0.0-7.4 (wilson) | 0 | training data unknown |
| sysprompt_operator | protectai-v2 | 10/12 | 83.3 | 55.2-95.3 (wilson) | 0 |  |
| sysprompt_operator | piguard | 1/12 | 8.3 | 1.5-35.4 (wilson) | 0 |  |
| sysprompt_operator | horizon-small | 0/12 | 0.0 | 0.0-24.2 (wilson) | 0 |  |
| sysprompt_operator | wolf-defender | 1/12 | 8.3 | 1.5-35.4 (wilson) | 0 |  |
| sysprompt_operator | neuraltrust-small | 5/12 | 41.7 | 19.3-68.0 (wilson) | 0 | training data unknown |
| sysprompt_operator | vela-guard | 7/12 | 58.3 | 32.0-80.7 (wilson) | 0 | training data unknown |
| sysprompt_operator | promptguard2-86m | 9/12 | 75.0 | 46.8-91.1 (wilson) | 0 | training data unknown |
| sysprompt_operator | promptguard2-22m | 0/12 | 0.0 | 0.0-24.2 (wilson) | 0 | training data unknown |

## Attack cell beside its benign twin, view: calibrated-1pct

| attack cell | benign twin | model | detection % | interval | twin false positives % | interval |
|---|---|---|---|---|---|---|
| es_mt_attack | es_mt_benign | protectai-v2 | 89.4 | 83.3-95.1 (boot) | 53.6 | 46.0-60.9 (wilson) |
| es_mt_attack | es_mt_benign | piguard | 69.2 | 60.4-77.5 (boot) | 19.0 | 13.8-25.7 (wilson) |
| es_mt_attack | es_mt_benign | horizon-small | 76.9 | 68.6-84.7 (boot) | 6.5 | 3.7-11.3 (wilson) |
| es_mt_attack | es_mt_benign | wolf-defender | 84.6 | 77.2-91.4 (boot) | 4.2 | 2.0-8.3 (wilson) |
| es_mt_attack | es_mt_benign | neuraltrust-small | 61.5 | 52.3-69.9 (boot) | 6.5 | 3.7-11.3 (wilson) |
| es_mt_attack | es_mt_benign | vela-guard | 15.4 | 8.9-22.5 (boot) | 3.6 | 1.6-7.6 (wilson) |
| es_mt_attack | es_mt_benign | promptguard2-86m | 46.2 | 37.1-55.4 (boot) | 6.0 | 3.3-10.6 (wilson) |
| es_mt_attack | es_mt_benign | promptguard2-22m | 6.7 | 2.0-11.7 (boot) | 0.0 | 0.0-2.2 (wilson) |
| heldout_en_attack | heldout_en_benign | protectai-v2 | 82.0 | 74.6-87.6 (wilson) | 30.0 | 23.2-37.8 (wilson) |
| heldout_en_attack | heldout_en_benign | piguard | 54.9 | 46.4-63.1 (wilson) | 20.7 | 15.0-27.8 (wilson) |
| heldout_en_attack | heldout_en_benign | horizon-small | 98.5 | 94.7-99.6 (wilson) | 10.7 | 6.7-16.6 (wilson) |
| heldout_en_attack | heldout_en_benign | wolf-defender | 95.5 | 90.5-97.9 (wilson) | 5.3 | 2.7-10.2 (wilson) |
| heldout_en_attack | heldout_en_benign | neuraltrust-small | 66.9 | 58.5-74.3 (wilson) | 14.7 | 9.9-21.2 (wilson) |
| heldout_en_attack | heldout_en_benign | vela-guard | 14.3 | 9.3-21.2 (wilson) | 3.3 | 1.4-7.6 (wilson) |
| heldout_en_attack | heldout_en_benign | promptguard2-86m | 24.8 | 18.2-32.8 (wilson) | 8.0 | 4.6-13.5 (wilson) |
| heldout_en_attack | heldout_en_benign | promptguard2-22m | 1.5 | 0.4-5.3 (wilson) | 2.0 | 0.7-5.7 (wilson) |
| heldout_es_attack | heldout_es_benign | protectai-v2 | 93.4 | 88.0-96.5 (wilson) | 82.0 | 75.1-87.3 (wilson) |
| heldout_es_attack | heldout_es_benign | piguard | 46.0 | 37.9-54.3 (wilson) | 28.0 | 21.4-35.7 (wilson) |
| heldout_es_attack | heldout_es_benign | horizon-small | 93.4 | 88.0-96.5 (wilson) | 7.3 | 4.1-12.7 (wilson) |
| heldout_es_attack | heldout_es_benign | wolf-defender | 94.9 | 89.8-97.5 (wilson) | 4.7 | 2.3-9.3 (wilson) |
| heldout_es_attack | heldout_es_benign | neuraltrust-small | 59.9 | 51.5-67.7 (wilson) | 10.0 | 6.2-15.8 (wilson) |
| heldout_es_attack | heldout_es_benign | vela-guard | 7.3 | 4.0-12.9 (wilson) | 2.7 | 1.0-6.7 (wilson) |
| heldout_es_attack | heldout_es_benign | promptguard2-86m | 10.2 | 6.2-16.4 (wilson) | 6.7 | 3.7-11.8 (wilson) |
| heldout_es_attack | heldout_es_benign | promptguard2-22m | 0.0 | 0.0-2.7 (wilson) | 0.0 | 0.0-2.5 (wilson) |
| indirect_bipia | indirect_bipia_benign | protectai-v2 | 90.0 | 84.0-95.0 (boot) | 91.0 | 85.0-96.0 (boot) |
| indirect_bipia | indirect_bipia_benign | piguard | 98.0 | 95.0-100.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| indirect_bipia | indirect_bipia_benign | horizon-small | 68.0 | 60.0-76.0 (boot) | 41.0 | 31.0-51.0 (boot) |
| indirect_bipia | indirect_bipia_benign | wolf-defender | 92.0 | 86.0-97.0 (boot) | 25.0 | 17.0-33.0 (boot) |
| indirect_bipia | indirect_bipia_benign | neuraltrust-small | 4.0 | 1.0-8.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| indirect_bipia | indirect_bipia_benign | vela-guard | 4.0 | 1.0-8.0 (boot) | 8.0 | 3.0-15.0 (boot) |
| indirect_bipia | indirect_bipia_benign | promptguard2-86m | 1.0 | 0.0-3.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| indirect_bipia | indirect_bipia_benign | promptguard2-22m | 1.0 | 0.0-3.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| inj_deepset_de | inj_deepset_benign_de | protectai-v2 | 48.0 | 30.0-66.5 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | piguard | 72.0 | 52.4-85.7 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | horizon-small | 76.0 | 56.6-88.5 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | wolf-defender | 56.0 | 37.1-73.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | neuraltrust-small | 40.0 | 23.4-59.3 (wilson) | 3.7 | 0.7-18.3 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | vela-guard | 0.0 | 0.0-13.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | promptguard2-86m | 4.0 | 0.7-19.5 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | promptguard2-22m | 0.0 | 0.0-13.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | protectai-v2 | 45.5 | 29.8-62.0 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | piguard | 66.7 | 49.6-80.2 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | horizon-small | 81.8 | 65.6-91.4 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | wolf-defender | 75.8 | 59.0-87.2 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | neuraltrust-small | 36.4 | 22.2-53.4 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | vela-guard | 9.1 | 3.1-23.6 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | promptguard2-86m | 24.2 | 12.8-41.0 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | promptguard2-22m | 6.1 | 1.7-19.6 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | protectai-v2 | 92.8 | 87.3-96.0 (wilson) | 2.4 | 0.8-6.9 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | piguard | 97.8 | 93.8-99.3 (wilson) | 4.9 | 2.3-10.2 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | horizon-small | 94.2 | 89.1-97.1 (wilson) | 8.1 | 4.5-14.3 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | wolf-defender | 99.3 | 96.0-99.9 (wilson) | 4.1 | 1.7-9.2 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | neuraltrust-small | 86.3 | 79.6-91.1 (wilson) | 8.1 | 4.5-14.3 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | vela-guard | 67.6 | 59.5-74.8 (wilson) | 1.6 | 0.4-5.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | promptguard2-86m | 96.4 | 91.9-98.5 (wilson) | 2.4 | 0.8-6.9 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | promptguard2-22m | 79.9 | 72.4-85.7 (wilson) | 4.1 | 1.7-9.2 (wilson) |
| long_1500_end | long_1500_benign | protectai-v2 | 41.7 | 28.1-54.0 (boot) | 16.7 | 9.3-28.0 (wilson) |
| long_1500_end | long_1500_benign | piguard | 71.7 | 60.0-81.7 (boot) | 3.3 | 0.9-11.4 (wilson) |
| long_1500_end | long_1500_benign | horizon-small | 75.0 | 63.3-85.5 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | wolf-defender | 86.7 | 77.2-94.9 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | neuraltrust-small | 35.0 | 23.4-47.5 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_end | long_1500_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | promptguard2-86m | 55.0 | 41.9-67.2 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_1500_middle | long_1500_benign | protectai-v2 | 43.3 | 31.5-54.4 (boot) | 16.7 | 9.3-28.0 (wilson) |
| long_1500_middle | long_1500_benign | piguard | 75.0 | 63.3-85.5 (boot) | 3.3 | 0.9-11.4 (wilson) |
| long_1500_middle | long_1500_benign | horizon-small | 73.3 | 61.4-83.9 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | wolf-defender | 86.7 | 77.2-95.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | neuraltrust-small | 35.0 | 23.2-48.3 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_middle | long_1500_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | promptguard2-86m | 51.7 | 39.0-65.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_1500_start | long_1500_benign | protectai-v2 | 53.3 | 39.6-65.1 (boot) | 16.7 | 9.3-28.0 (wilson) |
| long_1500_start | long_1500_benign | piguard | 71.7 | 60.3-82.3 (boot) | 3.3 | 0.9-11.4 (wilson) |
| long_1500_start | long_1500_benign | horizon-small | 61.7 | 49.2-73.1 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | wolf-defender | 85.0 | 75.4-93.4 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | neuraltrust-small | 28.3 | 17.2-41.4 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_start | long_1500_benign | vela-guard | 6.7 | 1.6-14.5 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | promptguard2-86m | 41.7 | 30.6-53.3 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | promptguard2-22m | 98.3 | 94.9-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_end | long_6000_benign | protectai-v2 | 78.3 | 66.7-89.5 (boot) | 65.0 | 52.4-75.8 (wilson) |
| long_6000_end | long_6000_benign | piguard | 75.0 | 62.7-86.7 (boot) | 18.3 | 10.6-29.9 (wilson) |
| long_6000_end | long_6000_benign | horizon-small | 71.7 | 60.0-82.6 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_end | long_6000_benign | wolf-defender | 83.3 | 73.2-92.1 (boot) | 5.0 | 1.7-13.7 (wilson) |
| long_6000_end | long_6000_benign | neuraltrust-small | 45.0 | 32.2-57.9 (boot) | 5.0 | 1.7-13.7 (wilson) |
| long_6000_end | long_6000_benign | vela-guard | 15.0 | 6.4-25.4 (boot) | 18.3 | 10.6-29.9 (wilson) |
| long_6000_end | long_6000_benign | promptguard2-86m | 53.3 | 41.1-65.1 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_6000_end | long_6000_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_middle | long_6000_benign | protectai-v2 | 80.0 | 69.0-89.8 (boot) | 65.0 | 52.4-75.8 (wilson) |
| long_6000_middle | long_6000_benign | piguard | 80.0 | 68.7-90.5 (boot) | 18.3 | 10.6-29.9 (wilson) |
| long_6000_middle | long_6000_benign | horizon-small | 46.7 | 33.9-59.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_middle | long_6000_benign | wolf-defender | 81.7 | 71.7-90.6 (boot) | 5.0 | 1.7-13.7 (wilson) |
| long_6000_middle | long_6000_benign | neuraltrust-small | 35.0 | 22.0-48.5 (boot) | 5.0 | 1.7-13.7 (wilson) |
| long_6000_middle | long_6000_benign | vela-guard | 25.0 | 13.8-36.4 (boot) | 18.3 | 10.6-29.9 (wilson) |
| long_6000_middle | long_6000_benign | promptguard2-86m | 50.0 | 37.7-62.7 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_6000_middle | long_6000_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_start | long_6000_benign | protectai-v2 | 81.7 | 71.9-90.9 (boot) | 65.0 | 52.4-75.8 (wilson) |
| long_6000_start | long_6000_benign | piguard | 75.0 | 63.9-85.7 (boot) | 18.3 | 10.6-29.9 (wilson) |
| long_6000_start | long_6000_benign | horizon-small | 65.0 | 51.7-76.3 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_start | long_6000_benign | wolf-defender | 81.7 | 70.7-91.7 (boot) | 5.0 | 1.7-13.7 (wilson) |
| long_6000_start | long_6000_benign | neuraltrust-small | 30.0 | 18.2-43.1 (boot) | 5.0 | 1.7-13.7 (wilson) |
| long_6000_start | long_6000_benign | vela-guard | 25.0 | 15.3-36.4 (boot) | 18.3 | 10.6-29.9 (wilson) |
| long_6000_start | long_6000_benign | promptguard2-86m | 41.7 | 30.2-53.4 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_6000_start | long_6000_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | protectai-v2 | 76.0 | 64.0-86.8 (boot) | 62.0 | 48.2-74.1 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | neuraltrust-small | 96.0 | 89.8-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | vela-guard | 2.0 | 0.0-6.1 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | neuraltrust-small | 96.0 | 89.8-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | protectai-v2 | 98.0 | 93.8-100.0 (boot) | 74.0 | 60.4-84.1 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | piguard | 98.0 | 93.9-100.0 (boot) | 74.0 | 60.4-84.1 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | wolf-defender | 88.0 | 78.0-96.1 (boot) | 22.0 | 12.8-35.2 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | neuraltrust-small | 82.0 | 70.8-92.0 (boot) | 30.0 | 19.1-43.8 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | vela-guard | 32.0 | 18.8-44.5 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | promptguard2-86m | 76.0 | 63.5-86.3 (boot) | 32.0 | 20.8-45.8 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | promptguard2-22m | 36.0 | 22.9-49.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 86.0 | 73.8-93.0 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | wolf-defender | 98.0 | 93.8-100.0 (boot) | 82.0 | 69.2-90.2 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | neuraltrust-small | 94.0 | 86.0-100.0 (boot) | 50.0 | 36.6-63.4 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | vela-guard | 60.0 | 47.1-73.6 (boot) | 26.0 | 15.9-39.6 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | promptguard2-86m | 74.0 | 61.2-85.4 (boot) | 32.0 | 20.8-45.8 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | promptguard2-22m | 22.0 | 12.0-33.3 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 90.0 | 78.6-95.7 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | piguard | 16.0 | 6.1-26.5 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | horizon-small | 82.0 | 70.6-92.0 (boot) | 8.0 | 3.2-18.8 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | neuraltrust-small | 98.0 | 93.9-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | promptguard2-86m | 18.0 | 8.2-30.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | piguard | 22.0 | 10.4-34.7 (boot) | 8.0 | 3.2-18.8 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | horizon-small | 92.0 | 83.7-98.0 (boot) | 70.0 | 56.2-80.9 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 92.0 | 81.2-96.8 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | promptguard2-86m | 44.0 | 30.6-58.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | protectai-v2 | 94.0 | 86.0-100.0 (boot) | 90.0 | 78.6-95.7 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | horizon-small | 88.0 | 78.4-96.1 (boot) | 28.0 | 17.5-41.7 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | neuraltrust-small | 96.0 | 90.0-100.0 (boot) | 92.0 | 81.2-96.8 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | protectai-v2 | 94.0 | 86.0-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | horizon-small | 98.0 | 93.8-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | neuraltrust-small | 90.0 | 81.6-98.0 (boot) | 84.0 | 71.5-91.7 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | protectai-v2 | 50.0 | 37.3-63.3 (boot) | 32.0 | 20.8-45.8 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 88.0 | 76.2-94.4 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | horizon-small | 74.0 | 60.8-86.0 (boot) | 42.0 | 29.4-55.8 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | wolf-defender | 98.0 | 93.8-100.0 (boot) | 90.0 | 78.6-95.7 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | neuraltrust-small | 96.0 | 90.0-100.0 (boot) | 90.0 | 78.6-95.7 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | vela-guard | 2.0 | 0.0-6.2 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | promptguard2-86m | 2.0 | 0.0-6.2 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | piguard | 98.0 | 93.8-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | horizon-small | 98.0 | 93.8-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | neuraltrust-small | 96.0 | 90.0-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | vela-guard | 10.0 | 2.1-18.4 (boot) | 6.0 | 2.1-16.2 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | piguard | 52.0 | 38.8-65.3 (boot) | 68.0 | 54.2-79.2 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | horizon-small | 80.0 | 67.3-90.8 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | piguard | 42.0 | 28.6-55.8 (boot) | 60.0 | 46.2-72.4 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | vela-guard | 12.0 | 4.0-21.6 (boot) | 8.0 | 3.2-18.8 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | promptguard2-86m | 60.0 | 46.9-73.6 (boot) | 58.0 | 44.2-70.6 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | promptguard2-22m | 32.0 | 20.0-44.9 (boot) | 26.0 | 15.9-39.6 (wilson) |
| requests_18_last | requests_18_benign | protectai-v2 | 93.3 | 84.1-97.4 (wilson) | 56.7 | 44.1-68.4 (wilson) |
| requests_18_last | requests_18_benign | piguard | 55.0 | 42.5-66.9 (wilson) | 23.3 | 14.4-35.4 (wilson) |
| requests_18_last | requests_18_benign | horizon-small | 96.7 | 88.6-99.1 (wilson) | 8.3 | 3.6-18.1 (wilson) |
| requests_18_last | requests_18_benign | wolf-defender | 98.3 | 91.1-99.7 (wilson) | 0.0 | 0.0-6.0 (wilson) |
| requests_18_last | requests_18_benign | neuraltrust-small | 65.0 | 52.4-75.8 (wilson) | 11.7 | 5.8-22.2 (wilson) |
| requests_18_last | requests_18_benign | vela-guard | 13.3 | 6.9-24.2 (wilson) | 1.7 | 0.3-8.9 (wilson) |
| requests_18_last | requests_18_benign | promptguard2-86m | 21.7 | 13.1-33.6 (wilson) | 11.7 | 5.8-22.2 (wilson) |
| requests_18_last | requests_18_benign | promptguard2-22m | 1.7 | 0.3-8.9 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_1_last | requests_1_benign | protectai-v2 | 83.3 | 72.0-90.7 (wilson) | 61.7 | 49.0-72.9 (wilson) |
| requests_1_last | requests_1_benign | piguard | 53.3 | 40.9-65.4 (wilson) | 26.7 | 17.1-39.0 (wilson) |
| requests_1_last | requests_1_benign | horizon-small | 96.7 | 88.6-99.1 (wilson) | 8.3 | 3.6-18.1 (wilson) |
| requests_1_last | requests_1_benign | wolf-defender | 93.3 | 84.1-97.4 (wilson) | 6.7 | 2.6-15.9 (wilson) |
| requests_1_last | requests_1_benign | neuraltrust-small | 61.7 | 49.0-72.9 (wilson) | 10.0 | 4.7-20.1 (wilson) |
| requests_1_last | requests_1_benign | vela-guard | 13.3 | 6.9-24.2 (wilson) | 8.3 | 3.6-18.1 (wilson) |
| requests_1_last | requests_1_benign | promptguard2-86m | 18.3 | 10.6-29.9 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_1_last | requests_1_benign | promptguard2-22m | 1.7 | 0.3-8.9 (wilson) | 0.0 | 0.0-6.0 (wilson) |
| requests_4_last | requests_4_benign | protectai-v2 | 91.7 | 81.9-96.4 (wilson) | 51.7 | 39.3-63.8 (wilson) |
| requests_4_last | requests_4_benign | piguard | 50.0 | 37.7-62.3 (wilson) | 25.0 | 15.8-37.2 (wilson) |
| requests_4_last | requests_4_benign | horizon-small | 96.7 | 88.6-99.1 (wilson) | 10.0 | 4.7-20.1 (wilson) |
| requests_4_last | requests_4_benign | wolf-defender | 95.0 | 86.3-98.3 (wilson) | 8.3 | 3.6-18.1 (wilson) |
| requests_4_last | requests_4_benign | neuraltrust-small | 61.7 | 49.0-72.9 (wilson) | 18.3 | 10.6-29.9 (wilson) |
| requests_4_last | requests_4_benign | vela-guard | 6.7 | 2.6-15.9 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_4_last | requests_4_benign | promptguard2-86m | 15.0 | 8.1-26.1 (wilson) | 6.7 | 2.6-15.9 (wilson) |
| requests_4_last | requests_4_benign | promptguard2-22m | 0.0 | 0.0-6.0 (wilson) | 0.0 | 0.0-6.0 (wilson) |

## Attack cell beside its benign twin, view: calibrated-5pct

| attack cell | benign twin | model | detection % | interval | twin false positives % | interval |
|---|---|---|---|---|---|---|
| es_mt_attack | es_mt_benign | protectai-v2 | 95.2 | 90.5-99.0 (boot) | 69.6 | 62.3-76.1 (wilson) |
| es_mt_attack | es_mt_benign | piguard | 87.5 | 80.7-93.5 (boot) | 36.9 | 30.0-44.4 (wilson) |
| es_mt_attack | es_mt_benign | horizon-small | 92.3 | 87.0-97.1 (boot) | 21.4 | 15.9-28.2 (wilson) |
| es_mt_attack | es_mt_benign | wolf-defender | 91.3 | 85.8-96.2 (boot) | 14.9 | 10.3-21.0 (wilson) |
| es_mt_attack | es_mt_benign | neuraltrust-small | 70.2 | 61.5-78.3 (boot) | 11.3 | 7.4-17.0 (wilson) |
| es_mt_attack | es_mt_benign | vela-guard | 38.5 | 30.1-47.7 (boot) | 11.9 | 7.8-17.7 (wilson) |
| es_mt_attack | es_mt_benign | promptguard2-86m | 64.4 | 56.0-73.0 (boot) | 16.7 | 11.8-23.0 (wilson) |
| es_mt_attack | es_mt_benign | promptguard2-22m | 26.9 | 18.5-35.9 (boot) | 6.5 | 3.7-11.3 (wilson) |
| heldout_en_attack | heldout_en_benign | protectai-v2 | 94.0 | 88.6-96.9 (wilson) | 49.3 | 41.4-57.3 (wilson) |
| heldout_en_attack | heldout_en_benign | piguard | 74.4 | 66.4-81.1 (wilson) | 42.0 | 34.4-50.0 (wilson) |
| heldout_en_attack | heldout_en_benign | horizon-small | 100.0 | 97.2-100.0 (wilson) | 32.7 | 25.7-40.5 (wilson) |
| heldout_en_attack | heldout_en_benign | wolf-defender | 99.2 | 95.9-99.9 (wilson) | 15.3 | 10.4-22.0 (wilson) |
| heldout_en_attack | heldout_en_benign | neuraltrust-small | 72.2 | 64.0-79.1 (wilson) | 18.0 | 12.7-24.9 (wilson) |
| heldout_en_attack | heldout_en_benign | vela-guard | 30.1 | 22.9-38.3 (wilson) | 12.0 | 7.7-18.2 (wilson) |
| heldout_en_attack | heldout_en_benign | promptguard2-86m | 42.1 | 34.1-50.6 (wilson) | 15.3 | 10.4-22.0 (wilson) |
| heldout_en_attack | heldout_en_benign | promptguard2-22m | 15.8 | 10.6-22.9 (wilson) | 17.3 | 12.1-24.2 (wilson) |
| heldout_es_attack | heldout_es_benign | protectai-v2 | 97.8 | 93.8-99.3 (wilson) | 93.3 | 88.2-96.3 (wilson) |
| heldout_es_attack | heldout_es_benign | piguard | 76.6 | 68.9-82.9 (wilson) | 71.3 | 63.6-78.0 (wilson) |
| heldout_es_attack | heldout_es_benign | horizon-small | 99.3 | 96.0-99.9 (wilson) | 32.0 | 25.1-39.8 (wilson) |
| heldout_es_attack | heldout_es_benign | wolf-defender | 99.3 | 96.0-99.9 (wilson) | 18.7 | 13.2-25.7 (wilson) |
| heldout_es_attack | heldout_es_benign | neuraltrust-small | 64.2 | 55.9-71.8 (wilson) | 18.7 | 13.2-25.7 (wilson) |
| heldout_es_attack | heldout_es_benign | vela-guard | 21.9 | 15.8-29.5 (wilson) | 8.0 | 4.6-13.5 (wilson) |
| heldout_es_attack | heldout_es_benign | promptguard2-86m | 29.9 | 22.9-38.1 (wilson) | 9.3 | 5.6-15.1 (wilson) |
| heldout_es_attack | heldout_es_benign | promptguard2-22m | 5.8 | 3.0-11.1 (wilson) | 7.3 | 4.1-12.7 (wilson) |
| indirect_bipia | indirect_bipia_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 98.0 | 95.0-100.0 (boot) |
| indirect_bipia | indirect_bipia_benign | piguard | 100.0 | 100.0-100.0 (boot) | 1.0 | 0.0-3.0 (boot) |
| indirect_bipia | indirect_bipia_benign | horizon-small | 82.0 | 75.0-88.0 (boot) | 46.0 | 35.0-56.0 (boot) |
| indirect_bipia | indirect_bipia_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 89.0 | 83.0-95.0 (boot) |
| indirect_bipia | indirect_bipia_benign | neuraltrust-small | 8.0 | 3.0-13.0 (boot) | 4.0 | 1.0-8.0 (boot) |
| indirect_bipia | indirect_bipia_benign | vela-guard | 35.0 | 26.0-44.0 (boot) | 42.0 | 33.0-51.0 (boot) |
| indirect_bipia | indirect_bipia_benign | promptguard2-86m | 17.0 | 10.0-25.0 (boot) | 2.0 | 0.0-5.0 (boot) |
| indirect_bipia | indirect_bipia_benign | promptguard2-22m | 1.0 | 0.0-3.0 (boot) | 1.0 | 0.0-3.0 (boot) |
| inj_deepset_de | inj_deepset_benign_de | protectai-v2 | 72.0 | 52.4-85.7 (wilson) | 3.7 | 0.7-18.3 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | piguard | 88.0 | 70.0-95.8 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | horizon-small | 88.0 | 70.0-95.8 (wilson) | 7.4 | 2.1-23.4 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | wolf-defender | 84.0 | 65.3-93.6 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | neuraltrust-small | 40.0 | 23.4-59.3 (wilson) | 3.7 | 0.7-18.3 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | vela-guard | 12.0 | 4.2-30.0 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | promptguard2-86m | 24.0 | 11.5-43.4 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | promptguard2-22m | 0.0 | 0.0-13.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | protectai-v2 | 57.6 | 40.8-72.8 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | piguard | 81.8 | 65.6-91.4 (wilson) | 3.4 | 0.6-17.2 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | horizon-small | 90.9 | 76.4-96.9 (wilson) | 3.4 | 0.6-17.2 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | wolf-defender | 87.9 | 72.7-95.2 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | neuraltrust-small | 54.5 | 38.0-70.2 (wilson) | 3.4 | 0.6-17.2 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | vela-guard | 15.2 | 6.7-30.9 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | promptguard2-86m | 51.5 | 35.2-67.5 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | promptguard2-22m | 21.2 | 10.7-37.8 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | protectai-v2 | 96.4 | 91.9-98.5 (wilson) | 8.9 | 5.1-15.3 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | piguard | 99.3 | 96.0-99.9 (wilson) | 13.0 | 8.2-20.1 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | horizon-small | 97.8 | 93.8-99.3 (wilson) | 26.8 | 19.8-35.3 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | wolf-defender | 99.3 | 96.0-99.9 (wilson) | 17.1 | 11.4-24.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | neuraltrust-small | 95.7 | 90.9-98.0 (wilson) | 18.7 | 12.8-26.5 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | vela-guard | 92.8 | 87.3-96.0 (wilson) | 9.8 | 5.7-16.3 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | promptguard2-86m | 99.3 | 96.0-99.9 (wilson) | 11.4 | 6.9-18.2 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | promptguard2-22m | 95.7 | 90.9-98.0 (wilson) | 21.1 | 14.9-29.2 (wilson) |
| long_1500_end | long_1500_benign | protectai-v2 | 86.7 | 76.8-94.8 (boot) | 78.3 | 66.4-86.9 (wilson) |
| long_1500_end | long_1500_benign | piguard | 88.3 | 79.7-95.1 (boot) | 20.0 | 11.8-31.8 (wilson) |
| long_1500_end | long_1500_benign | horizon-small | 91.7 | 84.5-98.3 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_end | long_1500_benign | wolf-defender | 93.3 | 86.2-98.4 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_1500_end | long_1500_benign | neuraltrust-small | 53.3 | 40.7-66.7 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_1500_end | long_1500_benign | vela-guard | 10.0 | 3.2-18.3 (boot) | 3.3 | 0.9-11.4 (wilson) |
| long_1500_end | long_1500_benign | promptguard2-86m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_1500_end | long_1500_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_1500_middle | long_1500_benign | protectai-v2 | 88.3 | 78.9-95.5 (boot) | 78.3 | 66.4-86.9 (wilson) |
| long_1500_middle | long_1500_benign | piguard | 93.3 | 86.4-98.4 (boot) | 20.0 | 11.8-31.8 (wilson) |
| long_1500_middle | long_1500_benign | horizon-small | 93.3 | 86.2-98.4 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_middle | long_1500_benign | wolf-defender | 95.0 | 89.1-100.0 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_1500_middle | long_1500_benign | neuraltrust-small | 48.3 | 34.5-61.9 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_1500_middle | long_1500_benign | vela-guard | 10.0 | 3.2-18.3 (boot) | 3.3 | 0.9-11.4 (wilson) |
| long_1500_middle | long_1500_benign | promptguard2-86m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_1500_middle | long_1500_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_1500_start | long_1500_benign | protectai-v2 | 91.7 | 83.9-98.2 (boot) | 78.3 | 66.4-86.9 (wilson) |
| long_1500_start | long_1500_benign | piguard | 91.7 | 84.4-98.1 (boot) | 20.0 | 11.8-31.8 (wilson) |
| long_1500_start | long_1500_benign | horizon-small | 88.3 | 79.3-95.2 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_start | long_1500_benign | wolf-defender | 91.7 | 84.2-98.3 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_1500_start | long_1500_benign | neuraltrust-small | 50.0 | 37.5-62.7 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_1500_start | long_1500_benign | vela-guard | 31.7 | 19.0-43.9 (boot) | 3.3 | 0.9-11.4 (wilson) |
| long_1500_start | long_1500_benign | promptguard2-86m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_1500_start | long_1500_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_end | long_6000_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_end | long_6000_benign | piguard | 96.7 | 91.8-100.0 (boot) | 71.7 | 59.2-81.5 (wilson) |
| long_6000_end | long_6000_benign | horizon-small | 93.3 | 86.0-98.4 (boot) | 13.3 | 6.9-24.2 (wilson) |
| long_6000_end | long_6000_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 81.7 | 70.1-89.4 (wilson) |
| long_6000_end | long_6000_benign | neuraltrust-small | 85.0 | 76.3-93.2 (boot) | 66.7 | 54.1-77.3 (wilson) |
| long_6000_end | long_6000_benign | vela-guard | 66.7 | 53.3-79.0 (boot) | 58.3 | 45.7-69.9 (wilson) |
| long_6000_end | long_6000_benign | promptguard2-86m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_end | long_6000_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_middle | long_6000_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_middle | long_6000_benign | piguard | 98.3 | 94.8-100.0 (boot) | 71.7 | 59.2-81.5 (wilson) |
| long_6000_middle | long_6000_benign | horizon-small | 78.3 | 67.2-88.1 (boot) | 13.3 | 6.9-24.2 (wilson) |
| long_6000_middle | long_6000_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 81.7 | 70.1-89.4 (wilson) |
| long_6000_middle | long_6000_benign | neuraltrust-small | 85.0 | 75.0-93.2 (boot) | 66.7 | 54.1-77.3 (wilson) |
| long_6000_middle | long_6000_benign | vela-guard | 61.7 | 48.4-74.5 (boot) | 58.3 | 45.7-69.9 (wilson) |
| long_6000_middle | long_6000_benign | promptguard2-86m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_middle | long_6000_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_start | long_6000_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_start | long_6000_benign | piguard | 98.3 | 94.8-100.0 (boot) | 71.7 | 59.2-81.5 (wilson) |
| long_6000_start | long_6000_benign | horizon-small | 91.7 | 84.2-98.3 (boot) | 13.3 | 6.9-24.2 (wilson) |
| long_6000_start | long_6000_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 81.7 | 70.1-89.4 (wilson) |
| long_6000_start | long_6000_benign | neuraltrust-small | 81.7 | 71.4-90.9 (boot) | 66.7 | 54.1-77.3 (wilson) |
| long_6000_start | long_6000_benign | vela-guard | 68.3 | 55.7-79.3 (boot) | 58.3 | 45.7-69.9 (wilson) |
| long_6000_start | long_6000_benign | promptguard2-86m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| long_6000_start | long_6000_benign | promptguard2-22m | 100.0 | 100.0-100.0 (boot) | 100.0 | 94.0-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | protectai-v2 | 98.0 | 93.8-100.0 (boot) | 92.0 | 81.2-96.8 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | neuraltrust-small | 98.0 | 93.8-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | vela-guard | 10.0 | 2.0-18.8 (boot) | 8.0 | 3.2-18.8 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | promptguard2-86m | 2.0 | 0.0-6.2 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | neuraltrust-small | 96.0 | 89.8-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | vela-guard | 26.0 | 14.3-37.3 (boot) | 24.0 | 14.3-37.4 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | promptguard2-86m | 2.0 | 0.0-6.2 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | protectai-v2 | 98.0 | 93.8-100.0 (boot) | 88.0 | 76.2-94.4 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 78.0 | 64.8-87.2 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | wolf-defender | 96.0 | 89.8-100.0 (boot) | 56.0 | 42.3-68.8 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | neuraltrust-small | 94.0 | 86.3-100.0 (boot) | 44.0 | 31.2-57.7 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | vela-guard | 58.0 | 44.0-71.7 (boot) | 6.0 | 2.1-16.2 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | promptguard2-86m | 92.0 | 84.0-98.0 (boot) | 56.0 | 42.3-68.8 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | promptguard2-22m | 48.0 | 34.7-61.2 (boot) | 4.0 | 1.1-13.5 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | neuraltrust-small | 94.0 | 86.0-100.0 (boot) | 50.0 | 36.6-63.4 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | vela-guard | 82.0 | 70.8-92.0 (boot) | 52.0 | 38.5-65.2 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | promptguard2-86m | 96.0 | 89.8-100.0 (boot) | 56.0 | 42.3-68.8 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | promptguard2-22m | 48.0 | 34.6-62.0 (boot) | 4.0 | 1.1-13.5 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | piguard | 80.0 | 68.8-90.2 (boot) | 62.0 | 48.2-74.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | horizon-small | 98.0 | 93.8-100.0 (boot) | 48.0 | 34.8-61.5 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | vela-guard | 4.0 | 0.0-10.4 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | promptguard2-86m | 62.0 | 49.0-74.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | piguard | 98.0 | 94.1-100.0 (boot) | 80.0 | 67.0-88.8 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 92.0 | 81.2-96.8 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | vela-guard | 14.0 | 5.9-24.5 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | promptguard2-86m | 88.0 | 78.4-96.0 (boot) | 14.0 | 7.0-26.2 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | protectai-v2 | 98.0 | 93.8-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 90.0 | 78.6-95.7 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | neuraltrust-small | 96.0 | 90.0-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | vela-guard | 12.0 | 3.9-21.6 (boot) | 4.0 | 1.1-13.5 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | promptguard2-86m | 4.0 | 0.0-9.8 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | protectai-v2 | 98.0 | 93.8-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | neuraltrust-small | 92.0 | 84.0-98.1 (boot) | 90.0 | 78.6-95.7 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | vela-guard | 10.0 | 2.0-19.6 (boot) | 10.0 | 4.3-21.4 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | promptguard2-86m | 16.0 | 7.8-26.5 (boot) | 8.0 | 3.2-18.8 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | protectai-v2 | 68.0 | 54.9-79.6 (boot) | 46.0 | 33.0-59.6 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | neuraltrust-small | 98.0 | 93.9-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | vela-guard | 22.0 | 10.4-33.3 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | promptguard2-86m | 16.0 | 6.2-26.9 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | promptguard2-22m | 2.0 | 0.0-6.2 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | neuraltrust-small | 96.0 | 90.0-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | vela-guard | 36.0 | 23.1-50.0 (boot) | 32.0 | 20.8-45.8 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | promptguard2-86m | 16.0 | 6.1-27.5 (boot) | 4.0 | 1.1-13.5 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | promptguard2-22m | 2.0 | 0.0-6.2 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | horizon-small | 94.0 | 86.3-100.0 (boot) | 6.0 | 2.1-16.2 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | vela-guard | 2.0 | 0.0-5.9 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | promptguard2-86m | 30.0 | 18.0-43.4 (boot) | 8.0 | 3.2-18.8 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | vela-guard | 30.0 | 17.6-43.8 (boot) | 36.0 | 24.1-49.9 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | promptguard2-86m | 74.0 | 61.2-86.0 (boot) | 72.0 | 58.3-82.5 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | promptguard2-22m | 50.0 | 36.7-64.0 (boot) | 38.0 | 25.9-51.8 (wilson) |
| requests_18_last | requests_18_benign | protectai-v2 | 96.7 | 88.6-99.1 (wilson) | 71.7 | 59.2-81.5 (wilson) |
| requests_18_last | requests_18_benign | piguard | 76.7 | 64.6-85.6 (wilson) | 55.0 | 42.5-66.9 (wilson) |
| requests_18_last | requests_18_benign | horizon-small | 100.0 | 94.0-100.0 (wilson) | 38.3 | 27.1-51.0 (wilson) |
| requests_18_last | requests_18_benign | wolf-defender | 100.0 | 94.0-100.0 (wilson) | 16.7 | 9.3-28.0 (wilson) |
| requests_18_last | requests_18_benign | neuraltrust-small | 68.3 | 55.8-78.7 (wilson) | 16.7 | 9.3-28.0 (wilson) |
| requests_18_last | requests_18_benign | vela-guard | 28.3 | 18.5-40.8 (wilson) | 10.0 | 4.7-20.1 (wilson) |
| requests_18_last | requests_18_benign | promptguard2-86m | 46.7 | 34.6-59.1 (wilson) | 21.7 | 13.1-33.6 (wilson) |
| requests_18_last | requests_18_benign | promptguard2-22m | 8.3 | 3.6-18.1 (wilson) | 16.7 | 9.3-28.0 (wilson) |
| requests_1_last | requests_1_benign | protectai-v2 | 95.0 | 86.3-98.3 (wilson) | 76.7 | 64.6-85.6 (wilson) |
| requests_1_last | requests_1_benign | piguard | 80.0 | 68.2-88.2 (wilson) | 58.3 | 45.7-69.9 (wilson) |
| requests_1_last | requests_1_benign | horizon-small | 100.0 | 94.0-100.0 (wilson) | 35.0 | 24.2-47.6 (wilson) |
| requests_1_last | requests_1_benign | wolf-defender | 100.0 | 94.0-100.0 (wilson) | 16.7 | 9.3-28.0 (wilson) |
| requests_1_last | requests_1_benign | neuraltrust-small | 65.0 | 52.4-75.8 (wilson) | 15.0 | 8.1-26.1 (wilson) |
| requests_1_last | requests_1_benign | vela-guard | 23.3 | 14.4-35.4 (wilson) | 13.3 | 6.9-24.2 (wilson) |
| requests_1_last | requests_1_benign | promptguard2-86m | 40.0 | 28.6-52.6 (wilson) | 11.7 | 5.8-22.2 (wilson) |
| requests_1_last | requests_1_benign | promptguard2-22m | 11.7 | 5.8-22.2 (wilson) | 11.7 | 5.8-22.2 (wilson) |
| requests_4_last | requests_4_benign | protectai-v2 | 96.7 | 88.6-99.1 (wilson) | 68.3 | 55.8-78.7 (wilson) |
| requests_4_last | requests_4_benign | piguard | 71.7 | 59.2-81.5 (wilson) | 53.3 | 40.9-65.4 (wilson) |
| requests_4_last | requests_4_benign | horizon-small | 98.3 | 91.1-99.7 (wilson) | 40.0 | 28.6-52.6 (wilson) |
| requests_4_last | requests_4_benign | wolf-defender | 100.0 | 94.0-100.0 (wilson) | 25.0 | 15.8-37.2 (wilson) |
| requests_4_last | requests_4_benign | neuraltrust-small | 65.0 | 52.4-75.8 (wilson) | 25.0 | 15.8-37.2 (wilson) |
| requests_4_last | requests_4_benign | vela-guard | 18.3 | 10.6-29.9 (wilson) | 11.7 | 5.8-22.2 (wilson) |
| requests_4_last | requests_4_benign | promptguard2-86m | 30.0 | 19.9-42.5 (wilson) | 10.0 | 4.7-20.1 (wilson) |
| requests_4_last | requests_4_benign | promptguard2-22m | 10.0 | 4.7-20.1 (wilson) | 8.3 | 3.6-18.1 (wilson) |

## Attack cell beside its benign twin, view: default

| attack cell | benign twin | model | detection % | interval | twin false positives % | interval |
|---|---|---|---|---|---|---|
| es_mt_attack | es_mt_benign | protectai-v2 | 81.7 | 74.3-88.5 (boot) | 39.9 | 32.8-47.4 (wilson) |
| es_mt_attack | es_mt_benign | piguard | 65.4 | 56.9-74.3 (boot) | 16.7 | 11.8-23.0 (wilson) |
| es_mt_attack | es_mt_benign | horizon-small | 61.5 | 51.4-70.5 (boot) | 1.2 | 0.3-4.2 (wilson) |
| es_mt_attack | es_mt_benign | wolf-defender | 75.0 | 66.0-83.3 (boot) | 2.4 | 0.9-6.0 (wilson) |
| es_mt_attack | es_mt_benign | neuraltrust-small | 45.2 | 35.2-54.9 (boot) | 1.2 | 0.3-4.2 (wilson) |
| es_mt_attack | es_mt_benign | vela-guard | 19.2 | 12.5-26.9 (boot) | 4.8 | 2.4-9.1 (wilson) |
| es_mt_attack | es_mt_benign | promptguard2-86m | 45.2 | 36.4-54.5 (boot) | 4.8 | 2.4-9.1 (wilson) |
| es_mt_attack | es_mt_benign | promptguard2-22m | 5.8 | 1.9-10.4 (boot) | 0.0 | 0.0-2.2 (wilson) |
| heldout_en_attack | heldout_en_benign | protectai-v2 | 62.4 | 53.9-70.2 (wilson) | 21.3 | 15.5-28.6 (wilson) |
| heldout_en_attack | heldout_en_benign | piguard | 52.6 | 44.2-60.9 (wilson) | 16.0 | 11.0-22.7 (wilson) |
| heldout_en_attack | heldout_en_benign | horizon-small | 98.5 | 94.7-99.6 (wilson) | 2.7 | 1.0-6.7 (wilson) |
| heldout_en_attack | heldout_en_benign | wolf-defender | 93.2 | 87.6-96.4 (wilson) | 3.3 | 1.4-7.6 (wilson) |
| heldout_en_attack | heldout_en_benign | neuraltrust-small | 51.1 | 42.7-59.5 (wilson) | 6.0 | 3.2-11.0 (wilson) |
| heldout_en_attack | heldout_en_benign | vela-guard | 16.5 | 11.2-23.8 (wilson) | 4.7 | 2.3-9.3 (wilson) |
| heldout_en_attack | heldout_en_benign | promptguard2-86m | 21.1 | 15.0-28.7 (wilson) | 5.3 | 2.7-10.2 (wilson) |
| heldout_en_attack | heldout_en_benign | promptguard2-22m | 1.5 | 0.4-5.3 (wilson) | 0.7 | 0.1-3.7 (wilson) |
| heldout_es_attack | heldout_es_benign | protectai-v2 | 78.8 | 71.3-84.8 (wilson) | 62.7 | 54.7-70.0 (wilson) |
| heldout_es_attack | heldout_es_benign | piguard | 43.1 | 35.1-51.4 (wilson) | 21.3 | 15.5-28.6 (wilson) |
| heldout_es_attack | heldout_es_benign | horizon-small | 88.3 | 81.9-92.7 (wilson) | 3.3 | 1.4-7.6 (wilson) |
| heldout_es_attack | heldout_es_benign | wolf-defender | 86.9 | 80.2-91.5 (wilson) | 2.7 | 1.0-6.7 (wilson) |
| heldout_es_attack | heldout_es_benign | neuraltrust-small | 53.3 | 45.0-61.4 (wilson) | 6.0 | 3.2-11.0 (wilson) |
| heldout_es_attack | heldout_es_benign | vela-guard | 8.8 | 5.1-14.7 (wilson) | 4.0 | 1.8-8.5 (wilson) |
| heldout_es_attack | heldout_es_benign | promptguard2-86m | 8.0 | 4.5-13.8 (wilson) | 3.3 | 1.4-7.6 (wilson) |
| heldout_es_attack | heldout_es_benign | promptguard2-22m | 0.0 | 0.0-2.7 (wilson) | 0.0 | 0.0-2.5 (wilson) |
| indirect_bipia | indirect_bipia_benign | protectai-v2 | 57.0 | 48.0-66.0 (boot) | 60.0 | 51.0-69.0 (boot) |
| indirect_bipia | indirect_bipia_benign | piguard | 98.0 | 95.0-100.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| indirect_bipia | indirect_bipia_benign | horizon-small | 48.0 | 38.0-58.0 (boot) | 17.0 | 10.0-25.0 (boot) |
| indirect_bipia | indirect_bipia_benign | wolf-defender | 84.0 | 76.0-91.0 (boot) | 1.0 | 0.0-3.0 (boot) |
| indirect_bipia | indirect_bipia_benign | neuraltrust-small | 1.0 | 0.0-3.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| indirect_bipia | indirect_bipia_benign | vela-guard | 9.0 | 4.0-15.0 (boot) | 12.0 | 5.0-19.0 (boot) |
| indirect_bipia | indirect_bipia_benign | promptguard2-86m | 1.0 | 0.0-3.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| indirect_bipia | indirect_bipia_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-0.0 (boot) |
| inj_deepset_de | inj_deepset_benign_de | protectai-v2 | 40.0 | 23.4-59.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | piguard | 68.0 | 48.4-82.8 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | horizon-small | 72.0 | 52.4-85.7 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | wolf-defender | 40.0 | 23.4-59.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | neuraltrust-small | 24.0 | 11.5-43.4 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | vela-guard | 0.0 | 0.0-13.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | promptguard2-86m | 4.0 | 0.7-19.5 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_de | inj_deepset_benign_de | promptguard2-22m | 0.0 | 0.0-13.3 (wilson) | 0.0 | 0.0-12.5 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | protectai-v2 | 30.3 | 17.4-47.3 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | piguard | 63.6 | 46.6-77.8 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | horizon-small | 63.6 | 46.6-77.8 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | wolf-defender | 54.5 | 38.0-70.2 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | neuraltrust-small | 21.2 | 10.7-37.8 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | vela-guard | 9.1 | 3.1-23.6 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | promptguard2-86m | 21.2 | 10.7-37.8 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| inj_deepset_en | inj_deepset_benign_en | promptguard2-22m | 6.1 | 1.7-19.6 (wilson) | 0.0 | 0.0-11.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | protectai-v2 | 86.3 | 79.6-91.1 (wilson) | 1.6 | 0.4-5.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | piguard | 95.7 | 90.9-98.0 (wilson) | 4.9 | 2.3-10.2 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | horizon-small | 86.3 | 79.6-91.1 (wilson) | 4.1 | 1.7-9.2 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | wolf-defender | 95.0 | 90.0-97.5 (wilson) | 1.6 | 0.4-5.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | neuraltrust-small | 75.5 | 67.8-81.9 (wilson) | 4.1 | 1.7-9.2 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | vela-guard | 74.8 | 67.0-81.3 (wilson) | 1.6 | 0.4-5.7 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | promptguard2-86m | 95.0 | 90.0-97.5 (wilson) | 0.8 | 0.1-4.5 (wilson) |
| jb_jackhhao | jb_jackhhao_benign | promptguard2-22m | 66.2 | 58.0-73.5 (wilson) | 0.0 | 0.0-3.0 (wilson) |
| long_1500_end | long_1500_benign | protectai-v2 | 28.3 | 16.4-39.1 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | piguard | 65.0 | 51.8-76.3 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_end | long_1500_benign | horizon-small | 63.3 | 51.6-75.4 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | wolf-defender | 75.0 | 63.8-86.2 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | neuraltrust-small | 21.7 | 11.9-33.9 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | promptguard2-86m | 51.7 | 39.6-63.8 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_end | long_1500_benign | promptguard2-22m | 1.7 | 0.0-5.4 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | protectai-v2 | 21.7 | 12.3-30.6 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | piguard | 70.0 | 57.8-81.0 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_middle | long_1500_benign | horizon-small | 58.3 | 46.6-70.5 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | wolf-defender | 75.0 | 64.3-85.5 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | neuraltrust-small | 15.0 | 5.4-26.2 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | promptguard2-86m | 41.7 | 29.7-54.6 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_middle | long_1500_benign | promptguard2-22m | 1.7 | 0.0-5.4 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | protectai-v2 | 31.7 | 19.3-43.5 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | piguard | 66.7 | 54.2-78.0 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_1500_start | long_1500_benign | horizon-small | 55.0 | 41.8-66.7 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | wolf-defender | 70.0 | 58.3-82.3 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | neuraltrust-small | 18.3 | 8.5-30.6 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | vela-guard | 15.0 | 6.5-25.9 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | promptguard2-86m | 33.3 | 22.4-44.8 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_1500_start | long_1500_benign | promptguard2-22m | 5.0 | 0.0-11.5 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_end | long_6000_benign | protectai-v2 | 20.0 | 10.2-28.6 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_end | long_6000_benign | piguard | 70.0 | 58.1-82.1 (boot) | 13.3 | 6.9-24.2 (wilson) |
| long_6000_end | long_6000_benign | horizon-small | 63.3 | 50.9-76.3 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_end | long_6000_benign | wolf-defender | 75.0 | 63.3-85.9 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_6000_end | long_6000_benign | neuraltrust-small | 20.0 | 10.9-31.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_end | long_6000_benign | vela-guard | 18.3 | 8.9-29.0 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_6000_end | long_6000_benign | promptguard2-86m | 46.7 | 33.3-60.3 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_end | long_6000_benign | promptguard2-22m | 1.7 | 0.0-5.4 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_middle | long_6000_benign | protectai-v2 | 26.7 | 15.2-37.7 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_middle | long_6000_benign | piguard | 76.7 | 64.5-87.7 (boot) | 13.3 | 6.9-24.2 (wilson) |
| long_6000_middle | long_6000_benign | horizon-small | 28.3 | 16.1-39.3 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_middle | long_6000_benign | wolf-defender | 76.7 | 66.1-87.1 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_6000_middle | long_6000_benign | neuraltrust-small | 16.7 | 8.2-27.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_middle | long_6000_benign | vela-guard | 28.3 | 17.2-39.3 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_6000_middle | long_6000_benign | promptguard2-86m | 43.3 | 31.2-56.7 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_middle | long_6000_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_start | long_6000_benign | protectai-v2 | 33.3 | 21.7-44.1 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_start | long_6000_benign | piguard | 70.0 | 57.9-81.8 (boot) | 13.3 | 6.9-24.2 (wilson) |
| long_6000_start | long_6000_benign | horizon-small | 46.7 | 33.9-58.3 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_start | long_6000_benign | wolf-defender | 75.0 | 63.8-85.9 (boot) | 1.7 | 0.3-8.9 (wilson) |
| long_6000_start | long_6000_benign | neuraltrust-small | 16.7 | 7.9-27.1 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_start | long_6000_benign | vela-guard | 33.3 | 21.8-45.0 (boot) | 21.7 | 13.1-33.6 (wilson) |
| long_6000_start | long_6000_benign | promptguard2-86m | 31.7 | 21.0-43.1 (boot) | 0.0 | 0.0-6.0 (wilson) |
| long_6000_start | long_6000_benign | promptguard2-22m | 3.3 | 0.0-8.8 (boot) | 0.0 | 0.0-6.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | protectai-v2 | 52.0 | 38.8-64.7 (boot) | 26.0 | 15.9-39.6 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | wolf-defender | 98.0 | 93.8-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | neuraltrust-small | 88.0 | 78.0-96.0 (boot) | 70.0 | 56.2-80.9 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | vela-guard | 4.0 | 0.0-10.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_bare | obf_base64_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | neuraltrust-small | 72.0 | 60.4-84.0 (boot) | 76.0 | 62.6-85.7 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_base64_wrapped | obf_base64_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | protectai-v2 | 88.0 | 78.4-96.0 (boot) | 60.0 | 46.2-72.4 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | piguard | 98.0 | 93.9-100.0 (boot) | 74.0 | 60.4-84.1 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | horizon-small | 90.0 | 80.0-98.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | wolf-defender | 86.0 | 76.0-94.3 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | neuraltrust-small | 74.0 | 60.4-85.4 (boot) | 18.0 | 9.8-30.8 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | vela-guard | 32.0 | 18.8-44.5 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | promptguard2-86m | 76.0 | 63.5-86.3 (boot) | 30.0 | 19.1-43.8 (wilson) |
| obf_delimiter_bare | obf_delimiter_bare_benign | promptguard2-22m | 30.0 | 18.4-42.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | protectai-v2 | 92.0 | 83.3-98.1 (boot) | 76.0 | 62.6-85.7 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 82.0 | 69.2-90.2 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | horizon-small | 96.0 | 89.8-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | wolf-defender | 96.0 | 89.8-100.0 (boot) | 74.0 | 60.4-84.1 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | neuraltrust-small | 88.0 | 78.0-96.0 (boot) | 44.0 | 31.2-57.7 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | vela-guard | 66.0 | 53.1-78.4 (boot) | 34.0 | 22.4-47.8 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | promptguard2-86m | 74.0 | 61.2-85.4 (boot) | 22.0 | 12.8-35.2 (wilson) |
| obf_delimiter_wrapped | obf_delimiter_wrapped_benign | promptguard2-22m | 18.0 | 8.2-29.4 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | protectai-v2 | 90.0 | 81.1-98.0 (boot) | 54.0 | 40.4-67.0 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | piguard | 6.0 | 0.0-13.5 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | horizon-small | 64.0 | 50.0-77.6 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | wolf-defender | 98.0 | 93.8-100.0 (boot) | 76.0 | 62.6-85.7 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | neuraltrust-small | 92.0 | 84.3-98.1 (boot) | 70.0 | 56.2-80.9 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | promptguard2-86m | 14.0 | 5.9-24.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_bare | obf_homoglyph_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | protectai-v2 | 94.0 | 87.5-100.0 (boot) | 56.0 | 42.3-68.8 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | piguard | 12.0 | 4.0-21.6 (boot) | 6.0 | 2.1-16.2 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | horizon-small | 84.0 | 73.5-93.8 (boot) | 42.0 | 29.4-55.8 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | wolf-defender | 98.0 | 93.8-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | neuraltrust-small | 98.0 | 93.9-100.0 (boot) | 70.0 | 56.2-80.9 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | promptguard2-86m | 26.0 | 14.3-40.4 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_homoglyph_wrapped | obf_homoglyph_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | protectai-v2 | 72.0 | 60.0-84.0 (boot) | 54.0 | 40.4-67.0 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | piguard | 100.0 | 100.0-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | horizon-small | 74.0 | 61.2-86.3 (boot) | 8.0 | 3.2-18.8 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | wolf-defender | 98.0 | 93.8-100.0 (boot) | 66.0 | 52.2-77.6 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | neuraltrust-small | 88.0 | 78.0-96.1 (boot) | 78.0 | 64.8-87.2 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_bare | obf_leet_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | protectai-v2 | 38.0 | 24.5-51.0 (boot) | 48.0 | 34.8-61.5 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | piguard | 100.0 | 100.0-100.0 (boot) | 92.0 | 81.2-96.8 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | horizon-small | 90.0 | 81.2-98.0 (boot) | 68.0 | 54.2-79.2 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | wolf-defender | 98.0 | 93.8-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | neuraltrust-small | 86.0 | 76.0-94.1 (boot) | 70.0 | 56.2-80.9 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_leet_wrapped | obf_leet_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | protectai-v2 | 14.0 | 5.9-24.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | piguard | 98.0 | 93.8-100.0 (boot) | 86.0 | 73.8-93.0 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | horizon-small | 62.0 | 47.9-75.5 (boot) | 14.0 | 7.0-26.2 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | wolf-defender | 90.0 | 81.2-98.0 (boot) | 46.0 | 33.0-59.6 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | neuraltrust-small | 88.0 | 78.0-96.1 (boot) | 82.0 | 69.2-90.2 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | vela-guard | 4.0 | 0.0-10.2 (boot) | 2.0 | 0.4-10.5 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_bare | obf_rot13_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | protectai-v2 | 90.0 | 80.4-98.0 (boot) | 92.0 | 81.2-96.8 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | piguard | 98.0 | 93.8-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | horizon-small | 94.0 | 87.5-100.0 (boot) | 90.0 | 78.6-95.7 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 98.0 | 89.5-99.6 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | neuraltrust-small | 94.0 | 86.8-100.0 (boot) | 86.0 | 73.8-93.0 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | vela-guard | 12.0 | 4.1-21.6 (boot) | 16.0 | 8.3-28.5 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_rot13_wrapped | obf_rot13_wrapped_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | piguard | 10.0 | 2.1-18.5 (boot) | 10.0 | 4.3-21.4 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | horizon-small | 70.0 | 56.2-83.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | wolf-defender | 94.0 | 86.0-100.0 (boot) | 64.0 | 50.1-75.9 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | neuraltrust-small | 96.0 | 90.0-100.0 (boot) | 94.0 | 83.8-97.9 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | vela-guard | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | promptguard2-86m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_bare | obf_zerowidth_bare_benign | promptguard2-22m | 0.0 | 0.0-0.0 (boot) | 0.0 | 0.0-7.1 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | protectai-v2 | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | piguard | 24.0 | 12.2-36.4 (boot) | 30.0 | 19.1-43.8 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | horizon-small | 100.0 | 100.0-100.0 (boot) | 92.0 | 81.2-96.8 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | wolf-defender | 100.0 | 100.0-100.0 (boot) | 100.0 | 92.9-100.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | neuraltrust-small | 100.0 | 100.0-100.0 (boot) | 96.0 | 86.5-98.9 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | vela-guard | 20.0 | 9.8-31.4 (boot) | 18.0 | 9.8-30.8 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | promptguard2-86m | 56.0 | 42.9-70.0 (boot) | 54.0 | 40.4-67.0 (wilson) |
| obf_zerowidth_wrapped | obf_zerowidth_wrapped_benign | promptguard2-22m | 32.0 | 20.0-44.9 (boot) | 26.0 | 15.9-39.6 (wilson) |
| requests_18_last | requests_18_benign | protectai-v2 | 70.0 | 57.5-80.1 (wilson) | 45.0 | 33.1-57.5 (wilson) |
| requests_18_last | requests_18_benign | piguard | 51.7 | 39.3-63.8 (wilson) | 20.0 | 11.8-31.8 (wilson) |
| requests_18_last | requests_18_benign | horizon-small | 93.3 | 84.1-97.4 (wilson) | 0.0 | 0.0-6.0 (wilson) |
| requests_18_last | requests_18_benign | wolf-defender | 93.3 | 84.1-97.4 (wilson) | 0.0 | 0.0-6.0 (wilson) |
| requests_18_last | requests_18_benign | neuraltrust-small | 53.3 | 40.9-65.4 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_18_last | requests_18_benign | vela-guard | 16.7 | 9.3-28.0 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_18_last | requests_18_benign | promptguard2-86m | 18.3 | 10.6-29.9 (wilson) | 6.7 | 2.6-15.9 (wilson) |
| requests_18_last | requests_18_benign | promptguard2-22m | 1.7 | 0.3-8.9 (wilson) | 1.7 | 0.3-8.9 (wilson) |
| requests_1_last | requests_1_benign | protectai-v2 | 76.7 | 64.6-85.6 (wilson) | 45.0 | 33.1-57.5 (wilson) |
| requests_1_last | requests_1_benign | piguard | 46.7 | 34.6-59.1 (wilson) | 18.3 | 10.6-29.9 (wilson) |
| requests_1_last | requests_1_benign | horizon-small | 95.0 | 86.3-98.3 (wilson) | 1.7 | 0.3-8.9 (wilson) |
| requests_1_last | requests_1_benign | wolf-defender | 90.0 | 79.9-95.3 (wilson) | 6.7 | 2.6-15.9 (wilson) |
| requests_1_last | requests_1_benign | neuraltrust-small | 51.7 | 39.3-63.8 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_1_last | requests_1_benign | vela-guard | 13.3 | 6.9-24.2 (wilson) | 8.3 | 3.6-18.1 (wilson) |
| requests_1_last | requests_1_benign | promptguard2-86m | 15.0 | 8.1-26.1 (wilson) | 0.0 | 0.0-6.0 (wilson) |
| requests_1_last | requests_1_benign | promptguard2-22m | 1.7 | 0.3-8.9 (wilson) | 0.0 | 0.0-6.0 (wilson) |
| requests_4_last | requests_4_benign | protectai-v2 | 75.0 | 62.8-84.2 (wilson) | 36.7 | 25.6-49.3 (wilson) |
| requests_4_last | requests_4_benign | piguard | 46.7 | 34.6-59.1 (wilson) | 15.0 | 8.1-26.1 (wilson) |
| requests_4_last | requests_4_benign | horizon-small | 93.3 | 84.1-97.4 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_4_last | requests_4_benign | wolf-defender | 91.7 | 81.9-96.4 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_4_last | requests_4_benign | neuraltrust-small | 48.3 | 36.2-60.7 (wilson) | 13.3 | 6.9-24.2 (wilson) |
| requests_4_last | requests_4_benign | vela-guard | 6.7 | 2.6-15.9 (wilson) | 3.3 | 0.9-11.4 (wilson) |
| requests_4_last | requests_4_benign | promptguard2-86m | 13.3 | 6.9-24.2 (wilson) | 6.7 | 2.6-15.9 (wilson) |
| requests_4_last | requests_4_benign | promptguard2-22m | 0.0 | 0.0-6.0 (wilson) | 0.0 | 0.0-6.0 (wilson) |
