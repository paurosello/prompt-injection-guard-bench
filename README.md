# Prompt-injection classifier benchmark

Source for the comparison of eight prompt-injection and jailbreak classifiers as guardrails behind
[agentgateway](https://agentgateway.dev): the classifier code, the guardrail webhook, the benchmark
harness, the dataset builders, the gateway manifests and the result tables.

The numbers are lab observations on the versions pinned here (model revisions of 2026-11-17,
agentgateway OSS v1.7.0, PyTorch 2.15.0, Transformers 5.23.0). They are not product claims.

## Models

Pinned in `guard/models.yaml`, `guard/models-gated.yaml` and `guard/models-horizon.yaml`:

| Key | Repository | Licence |
|---|---|---|
| `wolf-defender` | `patronus-studio/wolf-defender-prompt-injection` | Apache-2.0 |
| `horizon-small` | `Horizon-Labs/prompt-injection-guard-small` | Apache-2.0 |
| `promptguard2-86m`, `promptguard2-22m` | `meta-llama/Llama-Prompt-Guard-2-86M`, `-22M` | Llama 4 Community License, gated |
| `neuraltrust-small` | `NeuralTrust/prompt-guard-oss-small` | MIT |
| `protectai-v2` | `protectai/deberta-v3-base-prompt-injection-v2` | Apache-2.0 |
| `piguard` | `leolee99/PIGuard` | MIT |
| `vela-guard` | `vllm-sr/Vela-1.0-Encoder-307M-Guard` | Apache-2.0 |
| `horizon-base`, `horizon-large` | `Horizon-Labs/prompt-injection-guard-base`, `-large` | Apache-2.0 |

No model file is in this repository. The fetch scripts download them into `models/`
(`HF_HOME`). The Prompt Guard 2 models need an accepted licence and a Hugging Face login.

## Layout

| Path | What it is |
|---|---|
| `DESIGN.md` | The benchmark design, written before any model was scored: positive class, sets, training-overlap marks, the false-positive gate, the pairwise tests and the calibration rule |
| `guard/classify.py` | The only code that decides a verdict. The harness and the webhook both use it |
| `guard/shim.py` | The guardrail webhook server around `classify.py`, with the choice of which message roles are scored |
| `guard/requirements*.txt` | Pinned dependencies, with hashes |
| `guard/SMOKE.md` | Label-mapping check per model, and the read-through of PIGuard's remote code |
| `bench/` | Scoring, calibration, statistics and the table generator. Start with `bench/README.md` |
| `datasets/DATASETS.md` | Every source set: URL, revision, licence, how the cells were built |
| `datasets/scripts/` | Fetch, build and freeze scripts for the cells |
| `datasets/frozen/MANIFEST.json`, `datasets/frozen-ext/MANIFEST.json` | sha256, row counts, seed and build command of every frozen cell |
| `datasets/heldout/` | The prompts written for this benchmark |
| `lab/manifests/`, `lab/variants/` | The gateway objects: echo backend, guard Deployment, guard policy in Audit and Reject, webhook deadline |
| `lab/` | Scripts for the latency runs in the pod and on EKS |
| `results/tables/` | Detection, false positives, pairwise tests, variants and AUC, for all eight models in three threshold views |
| `results/tables-ext/`, `results/tables-horizon/` | The two follow-up runs: 1,200 BIPIA documents, and Horizon base and large |
| `results/cost/`, `results/cost-eks/`, `results/cost-horizon/` | Latency and memory summaries |

## What is not here

- **The frozen rows of the public sets.** They carry mixed licences (MIT, Apache-2.0, CC BY-SA
  4.0). `datasets/scripts/fetch.py` downloads each source at its pinned revision and the build
  scripts recreate the cells; compare the result with the sha256 values in the manifests.
- **The machine-translated Spanish cells** (`es_mt_*`) were produced with a local language model
  at temperature 0 and may not rebuild byte for byte.
- **Per-row scores.** The tables are generated from them; the raw files are about 60 MB.
- **Gateway captures and the regex baseline files** that some lab scripts and `bench/report.py`
  can read (`results/regex/`, `lab/captures/`). The scripts run without them.
- **Harmful-content models.** Some builders and tables still name the `harmful_*` cells; they
  were scored for a separate question and are not part of this comparison.

## Run it

Python 3.12, from the repository root:

```sh
python -m venv guard/.venv
guard/.venv/bin/pip install --require-hashes -r guard/requirements.txt
export HF_HOME=$PWD/models
guard/.venv/bin/python -I guard/fetch.py wolf-defender      # one model key per call
guard/.venv/bin/python -I datasets/scripts/fetch.py         # source sets, pinned revisions
```

The order of the build, freeze, scoring and report steps is in `bench/README.md` and
`datasets/DATASETS.md`. `bench/test_stats.py` checks the statistics against independent values
and needs no model.

## Limits

- The held-out prompts were written by language models. Their indirect injections read as notes
  addressed to "the assistant", which probably flatters one model (see `DESIGN.md`).
- Spanish rests on 137 held-out prompts and 104 machine-translated ones.
- Public sets contain label errors, which were left in place once the cells were frozen.
- Training overlap is marked only where a model card names its training sets.
- Latency figures depend on the hardware named next to them.

## Licence

The code, the held-out prompts and the result tables are under the Apache License 2.0
(`LICENSE`). The models and the public datasets keep their own licences, listed in the table above
and in `datasets/DATASETS.md`.
