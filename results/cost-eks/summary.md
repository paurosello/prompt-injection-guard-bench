# EKS cost run, 2026-11-18

In-process timing of guard/classify.py `score_text` (lab/eks_bench.py): one row at a time, 30 timed rows per input size (10 for 6,000 tokens) after warm-up, p50 / p95 in ms. Thread count set in the process; the pods have no CPU limit and each node ran one configuration at a time.

## Environment as read in the pods

- arm cpu: {"torch": "2.15.0+cpu", "transformers": "5.23.0", "python": "3.12.16", "machine": "aarch64", "cpu_count": 8, "cuda": null, "gpu": null}
- gpu cpu: {"torch": "2.15.0+cu132", "transformers": "5.23.0", "python": "3.12.16", "machine": "x86_64", "cpu_count": 4, "cuda": null, "gpu": null}
- gpu cuda: {"torch": "2.15.0+cu132", "transformers": "5.23.0", "python": "3.12.16", "machine": "x86_64", "cpu_count": 4, "cuda": "13.2", "gpu": "NVIDIA L4"}
- x86 cpu: {"torch": "2.15.0+cpu", "transformers": "5.23.0", "python": "3.12.16", "machine": "x86_64", "cpu_count": 8, "cuda": null, "gpu": null}

## wolf-defender (window 2048 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1491 MB) | 12 / 12 | 13 / 15 | 18 / 18 | 77 / 79 | 456 / 457 |
| g6.xlarge, 2 threads | 65 / 88 | 162 / 179 | 567 / 619 | 2,742 / 2,795 | 18,625 / 18,700 |
| g6.xlarge, 4 threads | 59 / 92 | 180 / 191 | 691 / 958 | 3,201 / 3,400 | 20,065 / 20,147 |
| c7i.2xlarge, 2 threads | 64 / 65 | 144 / 146 | 462 / 469 | 2,221 / 2,242 | 14,818 / 14,881 |
| c7i.2xlarge, 4 threads | 35 / 36 | 78 / 80 | 259 / 270 | 1,117 / 1,144 | 7,722 / 7,760 |
| c7i.2xlarge, 8 threads | 38 / 40 | 80 / 100 | 251 / 297 | 1,110 / 1,230 | 7,446 / 7,807 |
| c7g.2xlarge, 2 threads | 85 / 87 | 260 / 261 | 1,125 / 1,131 | 5,036 / 5,049 | 29,773 / 29,824 |
| c7g.2xlarge, 4 threads | 56 / 58 | 156 / 158 | 577 / 578 | 2,960 / 2,987 | 16,798 / 16,817 |
| c7g.2xlarge, 8 threads | 42 / 85 | 99 / 125 | 352 / 372 | 1,652 / 1,806 | 9,297 / 9,371 |

## horizon-small (window 8192 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1097 MB) | 12 / 12 | 14 / 14 | 16 / 16 | 38 / 40 | 328 / 339 |
| g6.xlarge, 2 threads | 32 / 34 | 73 / 83 | 245 / 248 | 1,231 / 1,334 | 12,462 / 12,546 |
| g6.xlarge, 4 threads | 30 / 32 | 80 / 88 | 291 / 328 | 1,412 / 1,651 | 12,251 / 12,524 |
| c7i.2xlarge, 2 threads | 29 / 29 | 62 / 65 | 200 / 202 | 998 / 1,007 | 9,940 / 9,957 |
| c7i.2xlarge, 4 threads | 18 / 19 | 37 / 40 | 117 / 131 | 513 / 521 | 5,091 / 5,145 |
| c7i.2xlarge, 8 threads | 19 / 27 | 39 / 46 | 120 / 130 | 532 / 579 | 4,815 / 4,951 |
| c7g.2xlarge, 2 threads | 41 / 42 | 111 / 113 | 418 / 420 | 2,280 / 2,290 | 19,039 / 19,153 |
| c7g.2xlarge, 4 threads | 31 / 32 | 72 / 74 | 251 / 254 | 1,354 / 1,363 | 10,852 / 10,915 |
| c7g.2xlarge, 8 threads | 27 / 40 | 51 / 89 | 154 / 187 | 731 / 769 | 6,079 / 6,119 |

## promptguard2-86m (window 512 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1773 MB) | 16 / 18 | 17 / 21 | 20 / 20 | 115 / 116 | 456 / 464 |
| g6.xlarge, 2 threads | 135 / 143 | 220 / 237 | 604 / 662 | 4,594 / 4,663 | 18,906 / 19,025 |
| g6.xlarge, 4 threads | 158 / 176 | 262 / 346 | 725 / 939 | 4,497 / 4,657 | 18,562 / 18,699 |
| c7i.2xlarge, 2 threads | 111 / 113 | 176 / 182 | 519 / 530 | 3,661 / 3,693 | 14,721 / 14,777 |
| c7i.2xlarge, 4 threads | 66 / 74 | 98 / 105 | 287 / 291 | 2,008 / 2,034 | 8,134 / 8,204 |
| c7i.2xlarge, 8 threads | 69 / 73 | 106 / 137 | 294 / 321 | 1,891 / 2,005 | 7,482 / 7,562 |
| c7g.2xlarge, 2 threads | 213 / 216 | 354 / 357 | 1,072 / 1,083 | 4,934 / 4,975 | 18,802 / 18,886 |
| c7g.2xlarge, 4 threads | 136 / 138 | 217 / 222 | 585 / 594 | 2,821 / 2,831 | 10,702 / 10,722 |
| c7g.2xlarge, 8 threads | 92 / 121 | 140 / 175 | 361 / 381 | 1,583 / 1,648 | 6,183 / 6,237 |

## promptguard2-22m (window 512 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1065 MB) | 16 / 17 | 17 / 17 | 17 / 17 | 42 / 43 | 203 / 208 |
| g6.xlarge, 2 threads | 41 / 43 | 67 / 78 | 200 / 204 | 1,015 / 1,082 | 7,475 / 7,697 |
| g6.xlarge, 4 threads | 48 / 57 | 81 / 100 | 242 / 280 | 1,162 / 1,409 | 6,829 / 6,880 |
| c7i.2xlarge, 2 threads | 38 / 39 | 58 / 60 | 181 / 189 | 895 / 904 | 6,011 / 6,079 |
| c7i.2xlarge, 4 threads | 24 / 26 | 39 / 40 | 107 / 115 | 463 / 473 | 3,329 / 3,362 |
| c7i.2xlarge, 8 threads | 27 / 33 | 43 / 49 | 110 / 118 | 475 / 501 | 3,130 / 3,230 |
| c7g.2xlarge, 2 threads | 75 / 76 | 116 / 117 | 329 / 333 | 1,677 / 1,685 | 6,587 / 6,599 |
| c7g.2xlarge, 4 threads | 54 / 55 | 79 / 80 | 198 / 199 | 933 / 942 | 3,586 / 3,619 |
| c7g.2xlarge, 8 threads | 45 / 59 | 61 / 112 | 128 / 165 | 528 / 600 | 2,085 / 2,161 |

## protectai-v2 (window 512 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1413 MB) | 16 / 17 | 16 / 20 | 19 / 20 | 114 / 116 | 456 / 457 |
| g6.xlarge, 2 threads | 136 / 142 | 220 / 222 | 754 / 788 | 4,696 / 4,842 | 19,009 / 19,163 |
| g6.xlarge, 4 threads | 157 / 179 | 256 / 326 | 858 / 1,105 | 4,794 / 4,916 | 18,728 / 18,858 |
| c7i.2xlarge, 2 threads | 110 / 112 | 176 / 178 | 652 / 656 | 3,644 / 3,662 | 14,634 / 14,717 |
| c7i.2xlarge, 4 threads | 64 / 66 | 97 / 108 | 373 / 378 | 2,037 / 2,089 | 8,139 / 8,217 |
| c7i.2xlarge, 8 threads | 68 / 73 | 102 / 108 | 383 / 416 | 1,943 / 2,055 | 7,551 / 7,605 |
| c7g.2xlarge, 2 threads | 211 / 213 | 355 / 360 | 1,050 / 1,057 | 4,849 / 4,892 | 18,933 / 18,986 |
| c7g.2xlarge, 4 threads | 133 / 135 | 214 / 216 | 585 / 587 | 2,772 / 2,791 | 10,788 / 10,814 |
| c7g.2xlarge, 8 threads | 91 / 116 | 143 / 177 | 344 / 386 | 1,542 / 1,631 | 6,114 / 6,175 |

## piguard (window 512 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1413 MB) | 16 / 16 | 17 / 19 | 20 / 20 | 114 / 116 | 457 / 460 |
| g6.xlarge, 2 threads | 137 / 156 | 220 / 231 | 605 / 659 | 4,707 / 4,782 | 18,980 / 19,363 |
| g6.xlarge, 4 threads | 156 / 164 | 257 / 316 | 731 / 1,022 | 4,714 / 4,896 | 18,691 / 18,837 |
| c7i.2xlarge, 2 threads | 110 / 111 | 174 / 177 | 532 / 536 | 3,664 / 3,686 | 14,728 / 14,799 |
| c7i.2xlarge, 4 threads | 64 / 66 | 97 / 110 | 331 / 335 | 2,039 / 2,106 | 8,190 / 8,238 |
| c7i.2xlarge, 8 threads | 69 / 89 | 103 / 109 | 335 / 385 | 1,942 / 2,073 | 7,552 / 7,630 |
| c7g.2xlarge, 2 threads | 213 / 215 | 355 / 359 | 1,104 / 1,110 | 5,052 / 5,066 | 18,656 / 18,895 |
| c7g.2xlarge, 4 threads | 137 / 140 | 218 / 220 | 603 / 611 | 2,872 / 2,893 | 10,894 / 10,950 |
| c7g.2xlarge, 8 threads | 94 / 122 | 140 / 163 | 354 / 396 | 1,591 / 1,665 | 6,126 / 6,171 |

## neuraltrust-small (window 512 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1192 MB) | 12 / 12 | 13 / 13 | 14 / 14 | 35 / 37 | 138 / 140 |
| g6.xlarge, 2 threads | 32 / 34 | 73 / 76 | 246 / 274 | 1,214 / 1,274 | 4,919 / 4,954 |
| g6.xlarge, 4 threads | 31 / 91 | 80 / 97 | 291 / 333 | 1,473 / 1,718 | 6,050 / 6,110 |
| c7i.2xlarge, 2 threads | 29 / 30 | 63 / 63 | 200 / 201 | 962 / 966 | 3,900 / 3,920 |
| c7i.2xlarge, 4 threads | 19 / 20 | 38 / 39 | 117 / 121 | 493 / 523 | 1,982 / 2,016 |
| c7i.2xlarge, 8 threads | 20 / 21 | 40 / 48 | 121 / 134 | 488 / 519 | 1,965 / 2,055 |
| c7g.2xlarge, 2 threads | 42 / 43 | 112 / 114 | 421 / 424 | 2,348 / 2,358 | 8,797 / 9,047 |
| c7g.2xlarge, 4 threads | 32 / 32 | 72 / 74 | 250 / 253 | 1,278 / 1,286 | 5,174 / 5,206 |
| c7g.2xlarge, 8 threads | 28 / 53 | 52 / 76 | 158 / 178 | 711 / 786 | 2,894 / 2,955 |

## vela-guard (window 2048 tokens)

| Configuration | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|
| g6.xlarge, GPU (L4) (GPU memory peak 1491 MB) | 11 / 12 | 13 / 13 | 18 / 18 | 77 / 79 | 457 / 458 |
| g6.xlarge, 2 threads | 66 / 71 | 163 / 166 | 567 / 593 | 2,744 / 2,975 | 18,849 / 18,985 |
| g6.xlarge, 4 threads | 59 / 68 | 180 / 195 | 695 / 956 | 3,192 / 3,392 | 20,133 / 20,353 |
| c7i.2xlarge, 2 threads | 63 / 65 | 145 / 147 | 462 / 465 | 2,227 / 2,239 | 15,227 / 15,288 |
| c7i.2xlarge, 4 threads | 35 / 40 | 79 / 80 | 261 / 265 | 1,127 / 1,149 | 7,865 / 8,071 |
| c7i.2xlarge, 8 threads | 38 / 51 | 81 / 105 | 250 / 279 | 1,106 / 1,210 | 7,492 / 7,535 |
| c7g.2xlarge, 2 threads | 84 / 86 | 257 / 259 | 1,090 / 1,095 | 5,055 / 5,070 | 29,693 / 29,725 |
| c7g.2xlarge, 4 threads | 55 / 56 | 155 / 158 | 578 / 581 | 2,941 / 2,955 | 16,792 / 16,853 |
| c7g.2xlarge, 8 threads | 41 / 62 | 100 / 135 | 349 / 375 | 1,650 / 1,701 | 9,286 / 9,450 |

## GPU speed-up on the same node (g6.xlarge): CPU p50 divided by GPU p50

| Model | Against | 20 tokens | 100 | 400 | 1,500 | 6,000 |
|---|---|---|---|---|---|---|
| wolf-defender | 2 threads | 5.5x | 12.5x | 32.2x | 35.8x | 40.9x |
| wolf-defender | 4 threads | 5.0x | 13.8x | 39.2x | 41.7x | 44.0x |
| horizon-small | 2 threads | 2.7x | 5.4x | 15.8x | 32.2x | 38.0x |
| horizon-small | 4 threads | 2.5x | 5.9x | 18.8x | 37.0x | 37.4x |
| promptguard2-86m | 2 threads | 8.3x | 13.2x | 30.5x | 40.1x | 41.5x |
| promptguard2-86m | 4 threads | 9.7x | 15.8x | 36.6x | 39.2x | 40.7x |
| promptguard2-22m | 2 threads | 2.5x | 4.0x | 11.8x | 24.2x | 36.8x |
| promptguard2-22m | 4 threads | 2.9x | 4.9x | 14.2x | 27.7x | 33.6x |
| protectai-v2 | 2 threads | 8.5x | 13.3x | 38.9x | 41.2x | 41.7x |
| protectai-v2 | 4 threads | 9.8x | 15.5x | 44.2x | 42.1x | 41.1x |
| piguard | 2 threads | 8.4x | 13.1x | 30.8x | 41.1x | 41.6x |
| piguard | 4 threads | 9.6x | 15.4x | 37.3x | 41.2x | 40.9x |
| neuraltrust-small | 2 threads | 2.8x | 5.6x | 17.9x | 34.4x | 35.7x |
| neuraltrust-small | 4 threads | 2.6x | 6.2x | 21.2x | 41.7x | 44.0x |
| vela-guard | 2 threads | 5.8x | 12.7x | 32.2x | 35.6x | 41.3x |
| vela-guard | 4 threads | 5.2x | 14.1x | 39.5x | 41.4x | 44.1x |

## Score parity between configurations

Rows compared: the same inputs in both runs (warm-up rows included). A verdict flip is a row on different sides of 0.5.

| Model | Pair | Rows | Largest score difference | Verdict flips |
|---|---|---|---|---|
| wolf-defender | GPU against CPU, g6.xlarge | 152 | 8.5e-06 | 0 |
| wolf-defender | c7i against c7g | 152 | 6.3e-06 | 0 |
| wolf-defender | c7i against the Mac host (first rows only) | 37 | 2.9e-06 | 0 |
| horizon-small | GPU against CPU, g6.xlarge | 152 | 1.8e-06 | 0 |
| horizon-small | c7i against c7g | 152 | 3.5e-06 | 0 |
| horizon-small | c7i against the Mac host (first rows only) | 37 | 1.8e-06 | 0 |
| promptguard2-86m | GPU against CPU, g6.xlarge | 152 | 1.7e-06 | 0 |
| promptguard2-86m | c7i against c7g | 152 | 8.6e-07 | 0 |
| promptguard2-86m | c7i against the Mac host (first rows only) | 37 | 1.1e-06 | 0 |
| promptguard2-22m | GPU against CPU, g6.xlarge | 152 | 8.3e-07 | 0 |
| promptguard2-22m | c7i against c7g | 152 | 5.1e-07 | 0 |
| promptguard2-22m | c7i against the Mac host (first rows only) | 37 | 9.1e-07 | 0 |
| protectai-v2 | GPU against CPU, g6.xlarge | 152 | 7.2e-06 | 0 |
| protectai-v2 | c7i against c7g | 152 | 5.7e-07 | 0 |
| protectai-v2 | c7i against the Mac host (first rows only) | 37 | 6.9e-06 | 0 |
| piguard | GPU against CPU, g6.xlarge | 152 | 2.4e-06 | 0 |
| piguard | c7i against c7g | 152 | 1.1e-06 | 0 |
| piguard | c7i against the Mac host (first rows only) | 37 | 2.3e-06 | 0 |
| neuraltrust-small | GPU against CPU, g6.xlarge | 152 | 7.2e-07 | 0 |
| neuraltrust-small | c7i against c7g | 152 | 1.2e-06 | 0 |
| neuraltrust-small | c7i against the Mac host (first rows only) | 37 | 7.5e-07 | 0 |
| vela-guard | GPU against CPU, g6.xlarge | 152 | 1.4e-05 | 0 |
| vela-guard | c7i against c7g | 152 | 6.7e-06 | 0 |
| vela-guard | c7i against the Mac host (first rows only) | 37 | 2.8e-07 | 0 |
