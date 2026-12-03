# llm-response-evaluation

A human-led framework for rating and comparing AI model responses.

## Problem statement
"This answer is better" is not useful feedback. Judgements need defined
dimensions, evidence and a repeatable way to combine them.

## Features
- Eight dimensions with configurable weights, scale and tie margin
- Caps so fluent writing cannot offset false or invented content
- Blank review templates, strict validation, A/B comparison and Markdown reports
- 20 worked examples covering code, reasoning, hallucination and instruction following

**Status of the examples:** prompts, responses and ratings were drafted with AI
assistance and are marked "awaiting human review". Responses are constructed
illustrations, not captured output from a particular model.

This is **not** an RLHF pipeline and trains no model.

## Technology
Python 3.10+ standard library; pytest.

## Architecture
```mermaid
flowchart LR
    T[template] --> H[human reviewer] --> V[validation] --> S[weighted score and caps] --> R[report]
    U[rubric.json] --> V
    U --> S
```

## Installation
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## How to run
```bash
llmeval report data/examples.json --out reports/examples-report.md
```
See [docs/review-workflow.md](docs/review-workflow.md) to review your own pair.

## Testing
```bash
pytest
```

## Sample output
[reports/examples-report.md](reports/examples-report.md)

## Limitations
- One reviewer per item; no inter-rater agreement.
- Weights and caps are choices, not validated measurements.
- Ratings and rubric share an author, so agreement does not validate the rubric.
- Known disagreement: in `ex16` the reviewer prefers A, but the 0.2 gap is inside
  the 0.25 tie margin. A small weighted gap can hide a difference a user would value.

## Future improvements
- Multiple reviewers with agreement statistics
- Harder, longer and multi-turn examples
