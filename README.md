# promptception

**At what depth does recursive meta-prompting become counterproductive?**

We ask an LLM to write a prompt that performs a task (level 1), a prompt that writes a prompt that performs the task (level 2), and so on, up to 5 levels. We measure the quality of the final output, prompt inflation, information loss, semantic drift and convergence toward a common template.

Inspired by the telephone-game protocol of Perez et al., *When LLMs Play the Telephone Game* (ICLR 2025, Inria Flowers), applied here to the level of abstraction rather than to the transmitted text.

## Contents
- `promptception.ipynb`: complete Colab notebook (generation, scoring, analysis, figures).
- `RESULTS.md`: detailed results, observations and limitations.
- `CHANGELOG.md`: every version of the notebook, with the issue encountered and the fix.

## Running it
1. Open the notebook in Google Colab.
2. Add your `ANTHROPIC_API_KEY` in the *Secrets* tab.
3. Run all. Results (`results_v2.jsonl`) and figures are written incrementally; a maximum budget stops the run cleanly.

## Results

| condition | depth 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Haiku · nested | 0.95 | 0.96 | 0.77 | 0.30 | 0.27 | 0.23 |
| Sonnet · nested | 0.97 | 0.95 | 0.90 | 0.89 | 0.83 | 0.84 |
| Haiku · explicit counter | 0.95 | 0.95 | 0.96 | 0.96 | 0.95 | 0.92 |

Mean score over 5 tasks (Haiku: 5 repetitions, Sonnet: 3).

- **With the nested formulation, Haiku breaks at depth 3.** Almost half of its final answers are still prompts: it loses count of the levels and writes a self-replicating prompt ("pass these same instructions on to the next one") that never performs the task.
- **The task statement itself is passed on almost intact.** The failure comes from controlling the recursion, not from information loss.
- **Sonnet holds up by inventing its own counter** ("Prompt B, level 2 of 4, 2 levels remain").
- **Giving Haiku an explicit counter almost entirely removes the collapse**: 0.92 at depth 5, better than Sonnet with the nested formulation. The problem is not the abstraction of meta-prompting but **state tracking**.
- **Thinking explodes with depth**: 85 → 2980 tokens per chain for nested Haiku (×35), versus 85 → 820 with the counter. Without explicit state, the model thinks more for a worse result.

![Main figure](fig0_main.png)

## Limitations
Few repetitions; a single wording of each formulation; counter not tested on Sonnet; LLM judge (Haiku) for the poem, including Sonnet's poems; MiniLM embeddings; the "answer is still a prompt" indicator relies on a regex; temperature not controllable (model default).
