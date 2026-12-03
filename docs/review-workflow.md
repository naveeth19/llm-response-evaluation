# Human review workflow

1. `llmeval template --id r001 --prompt "..." --a "..." --b "..." --out templates/r001.json`
2. Read the prompt and list its explicit and implied requirements before reading either response.
3. Verify factual claims against a primary source. Run any code.
4. Score each response on each dimension using the questions in `data/rubric.json`.
5. Record the preference and a rationale that cites specific evidence.
6. `llmeval report templates/r001.json`

If the rubric's preference differs from yours, the report shows both. Decide
whether your judgement or the rubric is wrong; do not adjust scores just to match.

## Relation to RLHF
Preference labels like these are one kind of input used to train reward models.
This repository only records and aggregates judgements. It does not train anything.
