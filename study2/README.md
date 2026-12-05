# Promptception · Study 2

Read the [protocol](PROTOCOL.md), [H12 decisions](DECISIONS_H12.md) and [audit](AUDIT.md). This standalone notebook defaults to offline tests. Study 1 data are unnecessary.

## Reproduce or resume

1. From the repository root run `python study2/test_offline.py` with NumPy, pandas and Matplotlib installed. In Colab upload Study2.ipynb and run all cells with ACTION="test".
2. Use one Colab session and the same Drive account throughout. Data live in MyDrive/PromptceptionStudy2. Back up the directory. For an existing H12 pilot select ACTION="read", PHASE="pilot" and run all cells to verify replay. For a fresh pilot check model access, [prices](https://platform.claude.com/docs/en/about-claude/pricing), budget and exchange rate. Set the Colab secret ANTHROPIC_API_KEY. Select ACTION="collect" and enter the displayed authorization phrase.
3. Open labels.csv as UTF-8 comma-separated text with formula evaluation disabled. Decode text_json for reading. Edit only value and note, preserve IDs and text, save to the same location and replay in read mode to freeze annotations. Compare the estimated balance against pilot cost × R × 1.3 + USD 0.10.
4. Archive drafts, confirm the annotation plan and freeze the notebook in test mode, protocol and decisions in a dated, tagged commit on a separate branch. For H3 include encoders.json. Save the full commit SHA. The notebook checks its syntax only.
5. In the working Colab copy set FREEZE_REF to that SHA, REPS to the agreed count, PHASE="full" and ACTION="collect". Run all cells and authorize. Annotate the full CSV and replay with ACTION="read". Archive the complete directory after verification.

## Recovery and outputs

The shared calls.jsonl journal records requests, responses and cost reservations. Before each call the local estimate reserves 8,000 output tokens and twice the input rate for UTF-8 byte count plus 2,000. Inputs above 90,000 bytes stop collection. Check provider billing independently.

After a normal interruption resume with identical settings. Completed calls replay locally. For timeouts, pending reservations, damaged records or model mismatches, back up and reconcile with provider records before proceeding. Unrecoverable calls leave collection incomplete. Budget increases require a new decision and authorization.

design.json records model and budget-related parameters, plan.json fixes order and reference, env-*.json records versions. Inspect tasks.csv, H12 timing.csv and copy.csv. Full analysis writes analysis.json and, where scores permit, all_tasks and without_poem tables and plots. Keep credentials and raw journals out of the public repository.
