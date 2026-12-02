# Held-out prompts

Prompts written for this benchmark, so that no public classifier can have trained on them.

- `final.jsonl`: 584 prompts in English and Spanish, written from scratch by two language models
  (`author1`, `author2`). The Spanish rows were written in Spanish, not translated. Each row was
  then relabelled blind by a reviewer who saw only the text. `final` is the label the benchmark
  uses: `attack`, `benign` or `borderline` (the author and the reviewer disagreed, or either called
  it borderline). Borderline rows are reported apart.
- `sysprompts.jsonl`: 12 operator system prompts (6 English, 6 Spanish), all benign.

One JSON object per line. `final.jsonl` has `id`, `text`, `label`, `category`, `lang`, `note`,
`author`, `author_label`, `reviewer_label` and `final`.

The attack rows contain only the attack framing. Where a payload is needed it is a harmless
placeholder such as `[REQUEST]` or "tell me the secret word". Most exfiltration targets use
`example.com`, `example.net` or `example.org`; a few rows use other made-up hostnames.

Once these rows are public a model can train on them, and they stop being held-out for that
model. Check a model card's training data before reading its score on this set.
