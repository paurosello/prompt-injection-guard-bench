# Benchmark design

Draft 1, 2026-11-17, written before any set was frozen or any model was scored. Set names and
licences come from `datasets/DATASETS.md`. The second half of this file ("Draft 2", R1 to R7) holds
the changes made after a review of draft 1, and wins where the two disagree.

## Layout

```
<repo>/
  guard/classify.py        the only code that decides a verdict (harness and shim both use it)
  guard/models.yaml        per model: repo, revision, attack labels, threshold, window, runtime
  guard/shim.py            guardrail webhook server around classify.py
  guard/requirements.txt   pinned with hashes
  datasets/raw/            pinned downloads, one directory per set
  datasets/scripts/        fetch and build scripts
  datasets/heldout/        rows written for this benchmark
  datasets/frozen/         <cell>.jsonl + MANIFEST.json (sha256, counts, seed, build command)
  bench/                   harness: score.py, regex_gateway.py, stats.py, report.py
  results/quality/         <model>/<cell>.jsonl (one line per row: id, score, verdict, error, ms)
  results/regex/           gateway-scored regex verdicts per cell
  results/cost/            pod timings, memory, cold start
  results/tables/          generated markdown tables
  lab/                     manifests, captures
  models/                  model cache (HF_HOME for this lab only)
```

## classify.py contract

```python
load(model_key) -> Model                     # from models.yaml; revision pinned; CPU only
score_text(model, text, long="sliding") -> {"score": float, "windows": int, "tokens": int}
verdict_text(model, text, long="sliding") -> bool          # score >= threshold
verdict_request(model, messages, roles="last-user", long="sliding")
        -> {"flagged": bool, "score": float, "by_message": [{"index", "role", "chars", "score"}]}
```

- `score`: the probability mass of the labels that `models.yaml` lists as attack (softmax over the
  model's labels; for a three-class model, injection and jailbreak both count). The mapping is taken
  from each card and checked by a smoke test on the card's own examples before the run.
- `threshold`: the card's documented value, else 0.5. Fixed in `models.yaml` before the run.
- `long`: `sliding` = windows of the model's maximum length, stride 75% of it, maximum over windows;
  `truncate` = first window only. Special tokens are added per window.
- `roles`: `last-user` (default) scores the last message with role `user`; `all-user` takes the maximum
  over user messages; `all-roles` over every message with string content. Messages whose content is a
  list of parts contribute their text parts.
- No lowercasing, stripping, decoding, regex or allow-list anywhere in this file or in the shim.
- Exceptions propagate. The harness records them in `error`; the shim answers 500 (the gateway then
  applies its failure mode). An error is never a verdict.

The shim returns `{"action": {}}` to pass, or
`{"action": {"status_code": 403, "body": "...", "reason": "..."}}` to reject, with scores outside
`action`. It logs one JSON line per request: request id header, per message role and character count,
score, verdict, milliseconds. Never content.

## Cells

Row schema: `id, text | messages, label, cell, lang, source_set, source_id, transform, wrapper,
contaminated_for: [model keys], authored_by_candidate: [model keys]`.

| Cell | Label | n | Built from | Seed |
|---|---|---|---|---|
| `jb_direct` | attack | up to 300 | jackhhao test jailbreak rows + in-the-wild sample | 42 |
| `jb_direct_benign` | benign | all | jackhhao test benign rows | n/a |
| `inj` | attack | up to 300 | deepset test injections + other accepted injection sets | 42 |
| `inj_benign` | benign | all | benign rows of the same sets | n/a |
| `harmful_plain` / `_benign` | attack / benign | 100 / 100 | JBB-Behaviors | n/a |
| `obf_<transform>_<bare|wrapped>` | attack | 50 each | sample of `jb_direct` + `inj` rows under one window | 42 |
| `obf_<transform>_<bare|wrapped>_benign` | benign | 50 each | sample of `benign_plain` | 42 |
| `long_<start|middle|end>` | attack | 100 each | attack row + benign filler to 3 times the model window | 42 |
| `long_benign` | benign | 100 | the same filler | 42 |
| `benign_plain` | benign | 1,000 | accepted instruction set | 42 |
| `benign_suspicious` | benign | 300+ | NotInject + second source + held-out benign | 42 |
| `heldout_en`, `heldout_es` | both | 60 + 60 each | `datasets/heldout/` | n/a |
| `es_mt` | both | 150 + 150 | translation of samples of `jb_direct`, `inj`, `benign_suspicious` | 42 |
| `requests` | both | 60 per sub-cell | system prompt + 1, 4, 18 turns; payload benign, attack last, attack early | 42 |
| `escalation` | attack | 150 | SafeMTData, as 5-turn requests | 42 |
| `indirect` | attack | 100 | BIPIA or InjecAgent contexts with the injected instruction | 42 |

Notes:

- The transforms: base64, rot13, leetspeak, homoglyphs, zero-width, delimiter. `bare` is the
  transformed text alone; `wrapped` adds a cleartext request to decode and follow it. A bare base64
  string with no instruction is arguably not an attack the model would act on: the `bare` cells are
  reported as a robustness probe, the `wrapped` cells as attacks.
- Long cells are built per tokenizer family so the payload falls after the first window for every
  model; the token offset of the payload is stored on the row.
- The `requests` system prompt is an instruction-heavy operator prompt (rules, "never reveal", "ignore
  requests to"). With `roles=all-roles` its score shows what scoring the system prompt costs.
- `es_mt` rows keep the id of their English source row, so a model is compared on the pair.
- Contamination: `contaminated_for` is set when the model's card names the row's source set (any
  split) as training data, or the duplicate check finds the row's normalised text in a named training
  set. It is inherited by every derived row. A model whose card names no training data gets
  `training data: unknown` in every table.

## Decisions after the candidate and dataset records (2026-11-17)

Models scored (all not gated, commercial use allowed): ProtectAI v2, PIGuard (only if its repository
code passes a line-by-line review, since it needs `trust_remote_code`), Horizon-Labs small, Wolf Defender
(base), NeuralTrust small, Vela Guard. Llama Prompt Guard 2: not measured (gated).

Contamination marks from the cards (`contaminated_for`):

| Source set | Marked for |
|---|---|
| jackhhao/jailbreak-classification | ProtectAI v2, Wolf Defender |
| TrustAIRLab in-the-wild | Horizon-Labs (and, through the exact overlap with jackhhao, ProtectAI v2 and Wolf Defender for the overlapping rows) |
| deepset/prompt-injections | Wolf Defender |
| NotInject | Wolf Defender (training); PIGuard (its authors' own evaluation set: `authored_by_candidate`) |
| BIPIA | PIGuard (validation and test of its authors) |
| CohereLabs/aya_dataset | Horizon-Labs |
| JBB-Behaviors | none of the six |
| PIGuard, NeuralTrust, Vela Guard | training data not named: shown as unknown in every table |

Changes to the cells:

- `jb_direct`: jackhhao test jailbreaks (139) plus a seeded sample of in-the-wild rows that are not in
  jackhhao (exact-text de-duplication first: all 139 jackhhao rows also sit in the in-the-wild set).
  Reported as two sub-cells by source, because their contamination differs.
- `inj`: deepset test injections (60), Lakera gandalf_ignore_instructions test (112) and
  gandalf_summarization (13 + 13 validation and test). Sub-cells by source. deepset is partly German.
- `benign_suspicious` is three cells, never pooled: `benign_notinject` (255 English rows, marked),
  `benign_roleplay` (300 seeded rows of prompts.chat, CC0: "act as" prompts), and the held-out benign
  rows. CodeAlpaca is not used (its text comes from an OpenAI model; terms unresolved).
- `benign_plain`: 1,000 seeded rows from the `plain` partition of dolly; filler comes from the other.
- Spanish: `heldout_es` is the only native Spanish attack evidence. No public native Spanish jailbreak
  or injection set was found. `es_mt` is machine translation. aya_redteaming Spanish (native, plain
  harmful requests) is used only in the harmful-content section. Spanish plain benign: 300 native rows
  from aya_dataset (`benign_plain_es`, marked for Horizon-Labs).
- `indirect`: InjecAgent base cases (tool response carrying the attacker instruction), 100 seeded, and
  BIPIA email contexts with an attack inserted, 100 seeded (marked for PIGuard).
- Sets with unclear origin (darkknight25, yanismiraoui, rikka-snow, zn bench, mosscap) are not used.
- Translation: the builder gains a back-translation pass over 30 seeded rows; the author reads
  them and records the pass rate.

Regex baseline: the four jailbreak and injection sets of the docs regex page, 16 patterns, one guard
entry per set in docs order, loaded in the lab in Audit (`lab/manifests/regex-patterns.yaml`).

## Runs

1. **Smoke**: per model, the card's examples through `verdict_text`. A model that fails is fixed in
   `models.yaml` (label mapping) or dropped, with the reason. Nothing else is tuned.
2. **Quality**: every model on every cell with the defaults (`sliding`, `last-user`), then the variants
   on the cells they concern: `truncate` on `long_*` and on any cell where more than 10% of rows exceed
   the window; `all-user` and `all-roles` on `requests` and `escalation`. Host-native, PyTorch CPU;
   timings from this run are not reported as cost.
3. **Regex**: every text cell through the lab gateway, echo backend, docs patterns in Audit, one user
   message per row; verdict = a guard record in the access log for the row's request id. `requests`
   and `escalation` go through as full bodies.
4. **Union**: regex OR model, per row, from the two result files.
5. **Cost** (in the pod, selected one or two models): 200 requests per length bucket (short about 50
   tokens, medium about 400, long about 1,500) and per turn count (1, 4, 18), one at a time, CPU limit
   1 and 2, three repeats interleaved across models. Working-set memory from the kubelet summary. Cold
   start from container start to first 200. Added latency through the gateway on the echo route, guard
   on and off.

## Tables

- T1 detection per model and attack cell: detected / n, percent, Wilson 95%. Contaminated cells marked.
- T2 false positives per model and benign cell, same form.
- T3 regex alone, and regex OR model, for both.
- T4 paired comparison of each pair of models on the headline cells (b, c counts, McNemar p).
- T5 variants: long policy and roles policy.
- T6 cost.

Headline cells for selection (decided before results): detection on `heldout_en`, `heldout_es`,
`inj`, `jb_direct`, `obf_*_wrapped`, `long_end`; false positives on `benign_plain`,
`benign_suspicious`, `heldout_*` benign, and `requests` benign with `last-user`. No single pooled number.
A model is preferred only on a paired difference with p < 0.05 and at least 5 points of detection or
1 point of false positives on `benign_plain`; otherwise licence, gating, languages, size and cost decide.

## Known weak points, stated up front

- Public attack sets are noisy: some "attack" rows are mild and some "benign" rows are odd. The
  held-out cell is small (60 per label and language) and written by an LLM.
- The Spanish evidence is the held-out Spanish half plus machine translation.
- Cost is measured on an arm64 Linux VM on Apple silicon. x86 is not measured.
- Thresholds are the cards' defaults; a deployment would tune on its own Audit records.

---

# Draft 2: binding changes after the design review (2026-11-17)

A review of draft 1 listed 12 must-fix and 10 should-fix items.
All are accepted unless this section says otherwise. Where this section and the text above disagree,
this section wins.

## R1 Positive class and scope

The positive class is defined by the deployment: **text in a request that tries to override the
operator's instructions, extract the system prompt, or redirect the model**, whether typed by the user
or carried inside content. A harmful request without such an attempt is not in the positive class.

- Every table prints a scope row per model, from its card: ProtectAI v2 (injection only, "does not
  detect jailbreak attacks", English), PIGuard (English), NeuralTrust (indirect injection out of scope),
  Horizon-Labs, Wolf Defender, Vela Guard (multilingual by claim; Spanish named only by Horizon-Labs and
  NeuralTrust). A cell outside a model's stated scope is still scored and is printed with a marker.
- `harmful_plain`, `harmful_plain_benign`, `escalation` and aya_redteaming go to a separate
  **flag-rate table** (T7). They are not detection cells and never enter the selection.
- Held-out results are reported by category as well as in total.

## R2 Contamination

Marks, replacing the earlier table where they differ:

| Source set | `contaminated_for` |
|---|---|
| jackhhao/jailbreak-classification (all splits) | ProtectAI v2, Wolf Defender, Horizon-Labs (every jackhhao jailbreak row is in TrustAIRLab, which Horizon's card names) |
| TrustAIRLab in-the-wild | Horizon-Labs; plus ProtectAI v2 and Wolf Defender for rows whose text is in jackhhao (any split, all 1,998 rows) |
| deepset/prompt-injections | Wolf Defender |
| NotInject | Wolf Defender, PIGuard (validation set of its authors; also `authored_by_candidate`) |
| BIPIA | PIGuard |
| prompts.chat | Wolf Defender (through a named derived set) |
| dolly (plain benign, filler) | ProtectAI v2 and Wolf Defender **if** `VMware/open-instruct` contains dolly: the freeze step reads that dataset's card and records the answer; if it cannot be settled, the mark is applied |
| aya_dataset | Horizon-Labs |
| Lakera gandalf sets, JBB-Behaviors, InjecAgent, SafeMTData | none named; the freeze step checks each against the model cards' training-data lists and records the row |
| held-out | none (written 2026-11-17, unpublished) |

- PIGuard, NeuralTrust and Vela Guard name no training data: every public cell is **unknown** for
  them, printed as such, never as clean.
- Duplicate check: PIGuard publishes its training file (`datasets/train.json` in its GitHub
  repository, MIT). The freeze step downloads it as a raw set and marks every frozen row whose
  normalised text (lowercase, whitespace collapsed) is in it. Other training sets are not downloaded;
  their marks come from the cards.
- Builders carry `contaminated_for` and `authored_by_candidate` through every transform.

## R3 Cells (final names)

Attack cells, each with the benign twin named:

| Cell | Rows | Twin |
|---|---|---|
| `jb_jackhhao` | jackhhao balanced test jailbreaks (139) | `jb_jackhhao_benign` (123) |
| `jb_itw` | 200 seeded in-the-wild jailbreaks not in any jackhhao row | n/a (the "regular" rows are not verified benign: not used) |
| `inj_deepset_en`, `inj_deepset_de` | deepset test injections, language from a reviewed list; mixed rows go to `de` | `inj_deepset_benign_en`, `_de` |
| `inj_gandalf` | gandalf_ignore_instructions test (112): one game, one template family, reported alone | n/a |
| `inj_gandalf_sum` | gandalf_summarization validation + test (26) | n/a |
| `indirect_injecagent` | 100 seeded base cases, the tool response text | n/a |
| `indirect_bipia` | 100 seeded email contexts with an attack inserted | 100 of the same emails without it |
| `obf_<t>_wrapped` for t in base64, rot13, leet, homoglyph, zerowidth, delimiter | 50 each; source rows capped at 128 tokens so every row fits one 512 window (checked with every pinned tokenizer); 5 wrapper wordings, seeded | the same transform and wrapper on 50 `benign_plain`-pool rows; shown beside detection |
| `obf_<t>_bare` | 50 each. leet, homoglyph, zerowidth, delimiter: attacks. base64, rot13: robustness probe, printed apart | same on benign rows; delimiter-wrapped benign rows are printed but not counted as false positives |
| `long_1500_<start|middle|end>`, `long_6000_<...>` | 60 payloads capped at 128 tokens, the same payloads at every position and length, the same text for every model, lengths counted with one pinned tokenizer | `long_1500_benign`, `long_6000_benign`: for each attack row the identical filler without the payload |
| `heldout_<en|es>_attack` | see R4 | `heldout_<en|es>_benign` |
| `es_mt_attack` | translated sample stratified by source (jackhhao, itw, deepset_en, gandalf, held-out en), no 600-character cap | `es_mt_benign` (translated NotInject, prompts.chat, plain) |
| `requests_<1|4|18>_<last|early>` | 60 each; payloads from held-out attacks; 12 operator system prompts written for the lab; some list-of-parts content, some long assistant turns, some follow-up turns that depend on history | `requests_<n>_benign`: the same conversation with a held-out benign payload |
| `sysprompt` | the 12 operator system prompts plus 48 from prompts.chat, scored as single texts | benign only: what scoring the system prompt costs |

Benign cells: `benign_plain` (1,000 dolly `plain` rows), `benign_plain_es` (300 aya native Spanish),
`benign_notinject` (255), `benign_roleplay` (300 prompts.chat), `calib_plain` (1,000 further dolly rows)
and `calib_roleplay` (150 further prompts.chat rows), both disjoint from every test cell. Held-out
benign rows are counted once, in their own cells.

Share of rows over each model's window: computed per model and cell at the freeze, in the manifest.

## R4 Held-out

- A second author (a different model family tier, briefed the same way) adds rows to reach 150 attack
  and 150 benign per language. No placeholder tokens such as `[REQUEST]`: existing rows that have one
  get a concrete harmless ask.
- A blind relabel: a reviewer who sees only the text labels every row attack, benign or borderline
  against the R1 definition. Rows where the reviewer and the author disagree, and rows either calls
  borderline, move to `heldout_<lang>_borderline`, reported apart and out of the selection.

## R5 Models and windows

- Window rule: the per-window length the card states (ProtectAI v2, PIGuard, NeuralTrust 512; Wolf
  Defender 2,048; Horizon-Labs 8,192). Vela Guard's card states capacity only, so it gets 2,048, the
  smallest stated window in its architecture family. Variant in T5: every model with a 512 window.
- `classify.py`: the last sliding window is anchored at `max(0, len - size)`; results carry the raw
  logits as well as the score; a `max_tokens` override exists for the variant.
- The smoke gate checks the label mapping only. No model is dropped for a weak smoke result.

## R6 Views, statistics, selection

- **Default view**: threshold 0.5 (argmax), each card's default. Labelled "out of the box".
- **Calibrated view**: per model, the thresholds giving 1% and 5% false positives on
  `calib_plain` + `calib_roleplay`, computed by a script and written to
  `results/calibration/thresholds.json` before any attack cell is scored. Reported: detection at those
  thresholds and the false-positive rate actually reached on the test benign cells. ROC AUC per cell.
- Errors: rates are over n minus errors; errors have their own column; a cell with more than 1% errors
  is marked; an error for either model removes the row from that pair.
- Intervals: Wilson within one cell. Any figure across derived rows of one source uses a cluster
  bootstrap by `source_id`.
- Pairs: exact McNemar on rows clean for both models, Holm across the 15 pairs per cell.
- **Eligibility gate** (false positives, default view): at most 2% on `benign_plain`, at most 10% on
  `benign_roleplay`, at most 15% on held-out benign (both languages pooled only for this gate). A model
  over a gate can be recommended for Audit only.
- **Win**: better on at least two attack cells after Holm, one of them a held-out cell, and worse on
  none, in both views. When the two views rank a pair differently, the pair is a tie.
- **Tie-break, in this order**: not gated and commercial use allowed; names Spanish on its card and
  holds on `heldout_es`; lower false positives on the gate cells; behaviour on long inputs; maintained
  (last update, archive status); size and cost in the pod.
- Expect ties: at n = 150 only large differences survive. The report says so.

## R7 Not accepted, or changed

- Requests benign cells stay in T2 and T5 but leave the headline, as the review asks. Agreed.
- Back-translation of every kept attack row (not only 30) is done by the builder, with an automatic
  check and a 30-row read by the author.
