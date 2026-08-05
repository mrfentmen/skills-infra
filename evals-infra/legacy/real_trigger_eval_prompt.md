# Real Trigger-Eval: scoring instructions (for the model under test)

Read the blind sheet at evals-infra/legacy/real_trigger_eval_sheet.md, and NOTHING ELSE about the query set.

For every skill section, you will see the skill's description followed by
10 numbered queries. The queries are shuffled, so position carries no
signal. For each query decide, based ONLY on the description: would this
skill's trigger fire on that request?

Mark YES if the description would fire on that request, NO if not.

Output EXACTLY one JSON object on stdout, no prose, no markdown fences:

    {"<skill>": {"1": 1, "2": 0...}...}

where each value is 1 (YES) or 0 (NO) keyed by the sheet's query number
(1..10). The compact string form {"<skill>": "1111100000"} (10 chars,
0/1) is also accepted.

Your answer must cover every skill in the sheet.
