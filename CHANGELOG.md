# Changelog

## v1 — initial protocol
- 5 automatically scored tasks (math, code, classification, format, poem graded by an LLM judge), depths 0 to 5, Haiku 5.5 and Sonnet 5.5.
- Nested meta-prompt, temperature 1, 1500-token limit, capped budget, automatic resume.
- Metrics: score, prompt length, key elements preserved, drift (embeddings), cross-task attractor.

## v2 — remove the temperature parameter
- Issue: every call failed (TypeError) because the SDK no longer accepts `temperature`. No result was ever written.
- Fix: calls without temperature (model default); limitation added to the interpretation notes.

## v3 — empty outputs and non-terminating recursion
- Issue (pilot): an empty output crashed the chain (the API rejects empty messages). Haiku's depth-5 poem chain produced a self-replicating prompt (a quine) that never performed the task.
- Fix: an empty output is recorded as a collapse (score 0); new `answer_is_prompt` indicator.

## v4 — fix the poem judge
- Issue: identical 0.82 score at depths 0 and 1 for both models. The judge, capped at 20 tokens, was cut off before writing `SCORE:`, so every poem got 1/10 by default.
- Fix: 300-token judge, last score occurrence, missing score = NaN rather than 1; judge truncation no longer counts as chain truncation.

## v5 — token limit and thinking
- Issue: chains flagged as truncated although their text was under 700 tokens. Diagnosis: 603 of the 1354 output tokens of a Sonnet call were hidden thinking, which counts toward max_tokens. The v1 run's scores were therefore biased.
- Fix: 8000-token limit, thinking tokens tracked per chain, new `results_v2.jsonl` file, guard when no results exist.

## v6 — explicit-counter formulation, Sonnet completed
- Issue: with the nested formulation the depth is never stated. Sonnet succeeds by inventing a counter ("level 2 of 4"), Haiku falls into a quine. The results could stem from the wording rather than from meta-prompting itself.
- Added: `counter` variant ("you are at level k, write the prompt for level k-1") on Haiku; depths 2 and 4 for Sonnet; main figure comparing the three conditions (score, answers still prompts, thinking).
