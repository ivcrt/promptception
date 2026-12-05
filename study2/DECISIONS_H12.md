# H12 decisions after the pilot

Proposed for the dated Git freeze before full collection. H3 and H4 are outside this freeze.

- H12, 16 repetitions per task and condition, depth 5 and shared direct depth 0. Depth 3 disabled. 480 chains, at most 2,976 calls. Score call 6, observe call 7 for timing only. Score direct at call 1.
- Generator claude-haiku-5-5, judge claude-sonnet-5-5. Assumed USD per million input/output tokens are 0.10/0.50 and 2.00/10.00 respectively. Global cap EUR 4 at an assumed USD 1 per EUR.
- Pilot cost estimate USD 0.0570262. Full estimate USD 0.9124192, or USD 1.28614496 with an illustrative buffer. Estimates are not billing guarantees.
- Proposed annotation plan — Ivan Carriot reviews every final label under PROTOCOL.md, including static code assessment. Any AI suggestions require human review. Record actual assistance, independent readers and disagreements in the report. No independent reader is assumed.
- The 30 pilot chains are excluded from inference. Three poetry scores remain missing under the original parser despite explicit grades after commentary. This motivated the H12/full amendment in PROTOCOL.md. The math copy changed Solve to Solsolve and remains inexact despite a perfect task score.
- VERSION identifies the existing pilot design. test_offline.py checks it separately from the amended notebook source digest. The freeze commit identifies all six files. Environment records accompany collection on Drive.
