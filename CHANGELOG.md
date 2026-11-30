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
