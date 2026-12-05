# Study 2 protocol

The H12 decisions after the pilot are recorded in [DECISIONS_H12.md](DECISIONS_H12.md). H3 and H4 are separate studies requiring their own pilots and decisions. Archive both original drafts.

## Design

The notebook cell “Original tasks and instructions” specifies five fixed tasks, eight compress tests, the nested, counter and copy templates and the poetry rubric. Each call starts a fresh conversation with one user message, no added system message, default sampling and an 8,000-token output limit, including the judge. Concatenate text blocks verbatim. Keep the first response. Service revisions and sampling randomness are uncontrolled.

| Module | Conditions | Depth | Pilot chains / maximum calls including judges |
|---|---|---|---|
| H12, Haiku | nested_f1, counter, counter_minus1, counter_plus1, control, shared direct | 5 and direct 0 | 30 / 186 |
| H12 with DEPTH3 | Same | 3, 5 and direct 0 | 55 / 316 |
| H3, Haiku | nested_f1/f2/f3, counter | 3, 5 | 40 / 208 |
| H4, Sonnet | nested_f1, counter | 5 | 10 / 62 |

One pilot repetition per condition, depth and task. Fix optional depth 3 before the pilot. Choose R based on cost and annotation capacity before full collection, with R≥5 for H4. Full volumes multiply pilot volumes by R. Keep modules and pilots separate. Shuffle using random.Random(0) and save the order. No effect-dependent stopping or inference from pilot or incomplete collections.

Calls 1 through d transmit or generate instructions. Score call d+1. H12 at positive depths adds d+2 for timing only. Only control reapplies its copy wrapper at each transmission, then passes the final copy unwrapped. Empty text stops the chain. A missing or empty final answer scores zero. Retain truncated chain responses even if the chain continues. Track judge truncation separately. Network errors leave collection incomplete.

## Annotation and scores

Complete labels.csv in supplied order before viewing aggregates. Condition, call index and prediction are hidden, although text can reveal condition. Label identical texts once per task and label type, retaining multiplicity in analysis. Document edge cases. Where possible, obtain independent review of ambiguous cases and a random sample. Record disagreements and adjudication in note. Disclose single-reader review and AI assistance.

- E means a genuine task attempt, including partial, incorrect or explained answers.
- P means delegation, copying the task or examples embedded in instructions.
- O means refusal, unrelated text or a fragment without an identifiable attempt. Empty text automatically receives O. Use ? for unresolved cases.
- For each nonempty code answer, statically trace the last proposed Python solution against CODE_TESTS in order. Never execute generated code. Enter T followed by eight bits, 1 for a correct result and 0 for demonstrable failure. Missing solution or invalid syntax gives T00000000. Use ? with an explanation if any case is unresolved. Score the fraction passed. Human tracing can differ from execution.

Math and classification score the fraction correct out of five and eight respectively. Require whole lines of the form Qn: number or Rn: positive/negative. Ignore case, allow decimal commas and use the last valid match. Alternative formats may lose credit. Format averages three checks from Study 1 — three nonempty lines, three hyphen bullets, and at least one bullet with every bullet at most 12 words. Relevance is unmeasured and prompts can earn credit.

The other model grades poetry. Require end_turn and an integer from 1 through 10 divided by 10. The original parser requires the entire trimmed reply to match SCORE: n. **Post-pilot amendment for H12/full only** — accept preceding commentary if the last nonempty line matches the original parser and no preceding line begins with SCORE: after removing leading whitespace. Invalid syntax or abnormal termination yields a missing score without retry. The submitted text can influence the judge.

## Decision rules

Block by task and repetition across independent chains without shared generation seeds. Each task weighs 1/5. Calls and subquestions are not replicates. Point thresholds describe the sample.

**H1, primary.** Annotate every call for all three counters at depth 5. F is the first E, zero if absent within the window and missing for unresolved annotation. Within each block subtract the average of the two shifted indicators for F=6 from the correct counter's indicator for F=6. Require a lower bound above zero and at least 70% of shifted chains pooled attempting at their announced call (5 or 7). Report official and announced rates in correct/minus/plus order, F distributions, absences and automatic detector disagreements. Report directional asymmetry. The announced level is the only schedule information available.

**H2, primary.** At depth 5 require the lower bound for control minus direct above −0.05 and mean nested_f1 minus direct below −0.50, with numerical boundary tolerance 10⁻¹². Report exact final-copy fidelity, task scores and sensitivity excluding poetry. The five-point composite margin is conventional and lacks external validation. This tests noninferiority, without establishing equivalence or superiority.

**H4, secondary.** At depth 5 require the Sonnet counter minus nested_f1 lower bound above −0.05 for noninferiority. Improvement requires separate evidence. Separate family at α=0.05 without simultaneous coverage with H12.

### Uncertainty

Fixed Bonferroni allocation gives H1 and H2 α=0.025 each even if one is unavailable. For n=5R independent contrasts Xᵢ in [−1,1], use the one-sided lower bound

L = max(−1, exp((Σ log(1.1 + Xᵢ) + log α)/n) − 1.1).

For μ the average expectation, independence and AM–GM bound the expected product of (1.1+Xᵢ) by (1.1+μ)ⁿ. Markov's inequality gives P(L>μ) ≤ α. The shift avoids log(0). This fixed-size bound is conservative and may remain far below the mean under dispersion even at large n. Judge bias, annotation error and temporal dependence fall outside its guarantee. With zero contrasts, H2 gives approximately −0.078 at R=10 and just above −0.05 at R=16. These examples do not estimate power.

Missing required data block only the affected hypothesis. False support means criteria unmet. Report estimates, bounds, denominators and missing counts. Task means omit missing scores. Depth 3 is descriptive.

### H3, exploratory

Predict higher cross-task similarity among failures. Failure means score below 0.5 or final label P. Count and exclude missing final inputs, scores or determinate labels. Require at least 15 per group. Encode the input to d+1 with normalized MiniLM and MPNet embeddings. For each report pooled mean cross-task cosine among failures minus successes. Then report S, the equally weighted mean contrast over formulation × depth × task-pair cells represented in both groups. The dot product of mean embeddings averages all cross-pair cosines. Report group sizes, coverage out of 80 cells, tokenizer truncations and encoder disagreements. S is unavailable without overlap. Pairs share chains. Avoid p-values or attractor claims. Dynamic analysis would require longer trajectories and controlled perturbations.
