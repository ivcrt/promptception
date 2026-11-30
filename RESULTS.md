# Promptception: detailed results (November 30, 2026)

Three conditions: Haiku 5.5 with a nested meta-prompt (5 repetitions), Sonnet 5.5 nested (3 repetitions), Haiku 5.5 with an explicit level counter (5 repetitions). 5 tasks (math, code, classification, format, poem), depths 0 to 5. No system prompt, default temperature. Notebook: `promptception.ipynb` (v6).

## Main result
**Recursive meta-prompting does not break because of abstraction, but because of state tracking.** With the nested formulation (the depth is never stated), Haiku collapses at depth 3. With an explicit counter ("you are at level k, write the prompt for level k-1"), it stays at 0.92 at depth 5, better than Sonnet with the nested formulation.

| condition | depth 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Haiku · nested | 0.95 | 0.96 | 0.77 | 0.30 | 0.27 | 0.23 |
| Sonnet · nested | 0.97 | 0.95 | 0.90 | 0.89 | 0.83 | 0.84 |
| Haiku · explicit counter | 0.95 | 0.95 | 0.96 | 0.96 | 0.95 | 0.92 |

- Final answer that is still a prompt, at depth 5: 48% (nested Haiku), 7% (nested Sonnet), 4% (Haiku with counter).
- Thinking tokens per chain, from depth 0 to 5: 85 → 2980 (nested Haiku), 27 → 1681 (nested Sonnet), 85 → 820 (Haiku with counter).

## Observations
1. **Nested Haiku breaks at depth 3.** Its failure mode is a quine: it loses count of the levels and writes a self-replicating prompt ("pass these same instructions on to the next one") that never performs the task. It even copies a truncated text "word for word".
2. **The failure does not come from information loss.** The key elements of the task statement remain present at about 100% (except classification for Haiku at depth 5). The content gets through; the execution never happens.
3. **Sonnet invents an explicit counter on its own** ("Prompt B, level 2 of 4, 2 levels remain", then "do not write another prompt, do the task"), and the chain terminates correctly.
4. **Giving Haiku the counter fixes the problem.** The chains count down cleanly. Haiku even adds its own safeguard ("write the prompt for level 2, then stop") and trims the level-0 prompt down to the task alone.
5. **Thinking explodes with depth**, much more without explicit state: at depth 5, nested Haiku thinks 3.6 times more than with the counter, for a score 4 times lower.
6. **The attractor is moderate.** Similarity between prompts for different tasks rises from 0.14 to about 0.4, while similarity between prompts for the same task falls. Prompts converge toward a common template without becoming interchangeable.
7. **Prompt inflation happens in a single step.** From depth 0 to 1, length grows 2 to 6 times, then plateaus around 1,000 to 2,000 characters.

## Limitations
Few repetitions (5 / 3); a single wording of each formulation; counter not tested on Sonnet; LLM judge (Haiku), including for Sonnet's poems; MiniLM embeddings; the "answer is still a prompt" indicator relies on a regex; temperature not controllable.

The bugs encountered and fixed across versions are detailed in `CHANGELOG.md`.
