# Consolidation audit · 5 December 2026

## Provenance

The original audit reconstructed nine commits and verified seven Git blobs at [6013529](https://github.com/ivcrt/promptception/tree/60135295d883e6675b0a2cb825fe505c0c90119f). results_v2.jsonl belongs to Study 1 after the token-limit revision.

All 365 historical records had scores and none flagged truncation. Direct tasks and initial prompts matched exactly after mapping maths/math and poeme/poem. Missing formulation or imbrique maps to nested, compteur to counter. Haiku shares depth 0. Stored scores reproduced the rounded results at all six depths without executing historical code or rescoring.

| Study 1 | n per depth | d0 | d3 | d5 |
|---|---:|---:|---:|---:|
| Haiku nested | 25 | 0.952 | 0.301 | 0.232 |
| Haiku counter | 25 | shared | 0.956 | 0.924 |
| Sonnet nested | 15 | 0.967 | 0.893 | 0.840 |

The changelog records removal of temperature, a 20-token judge limit, empty responses, the move to 8,000 tokens and the counter. Simultaneous changes in length, phrasing, copying and stopping rules prevent isolating state tracking.

## Decisions across drafts

The broad draft covered two encoders and Sonnet. The narrower draft prioritized H1/H2. The consolidated design retains independent pilots, optional depth 3 and serialized per-call journaling with recovery. Human timing labels cover every relevant H1 call. High per-call agreement need not recover first execution, and prediction-balanced sampling distorts population recall. Static review replaces subprocess execution and AST filtering. Poetry uses a cross-model judge with range and termination checks. Missing final inputs stay missing and are excluded from H3.

Percentile bootstrap intervals can collapse at ceilings or constant indicators. Bootstrap tail mass need not be calibrated under the null. The protocol uses a finite-sample bound, fixed primary family, separate H4 and descriptive H3.

## Interpretation and related work

- H1 measures instruction following within a finite window. The model sees only the announced schedule. [Meta Prompting](https://arxiv.org/abs/2311.11482) discusses prompt composition.
- H2 compares procedures on five fixed tasks. Copy instructions are reapplied. Composite scores mix accuracy, format and subjective quality. Historical scores are not interchangeable with new scores. Cross-model grading and sensitivity analysis address some [judge biases](https://arxiv.org/abs/2306.05685).
- H3 conditions on an outcome. Shared templates, length, truncation and group composition can induce differences even after stratification. Endpoint similarity alone cannot establish attraction or cycles. See [Perez et al.](https://hal.science/hal-04714994v2) and [Wang and Li](https://arxiv.org/abs/2502.15208).
- H4 compares formulations within Sonnet. Judges differ across models and services may change over time. Cross-model differences cannot identify a causal size effect.

## Verification scope

Offline tests cover simulated pilots, replay, spending limits, timeouts, truncation, empty answers, annotation, missing data, synthetic contrasts, cosine calculations and H12 exports. Hosted Colab, live billing and encoder downloads fall outside these tests. The English edition retains the original design ID and adds the H12/full poetry amendment. Historical identifiers below are verbatim.

## Original Git blobs and draft SHA-256 digests
```
8e571e8e7468905d696d4418d90189b14fcc9fc1 .gitignore
4a8a08c411625dc60d133ffb76027f6b9f032119 CHANGELOG.md
e1fd6a51beaf4a977188ebc80ca8577243f21128 README.md
dae59e5c0a90dd5483891fd3828684e0c5364854 RESULTS.md
11895b42cf96c24d946b6ca5e297d3dba590ee64 results_v2.jsonl
a67a2b43f2a6be7df9e7af6582cb7e6d8b3246e3 promptception.ipynb
49aa133fe1891e2f4c8acc51cd472e999150f1de fig0_main.png
9d9c732db6bd312a8a7c7a564e51cfd8e5d2e49551a380c4704ff604068dc7b0  upload/PREREG.md
7814c394923dc1686d5462ddddf575302d5165a97622ecf1f7ab06bb3da428c2  upload/PREREG_H1_H2.md
af55f6244f3a3a0f5576f44a0890bc759f365b4dc119cf65d6afd1bb513ed10b  upload/promptception_v2.ipynb
f8dd8c9cfe47151bf70f472f68472907b36131f5a69214f5b862fe5ce47c0cee  upload/promptception_v2_H1_H2.ipynb
```
