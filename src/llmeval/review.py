"""Review workflow: blank template -> human fills it -> validate -> report."""

from .scoring import overall, preference


def blank_review(example_id: str, prompt: str, a: str, b: str, rubric: dict) -> dict:
    empty = {name: None for name in rubric["dimensions"]}
    return {
        "id": example_id, "category": "", "prompt": prompt, "reviewer": "",
        "responses": {"A": {"text": a, "scores": dict(empty)}, "B": {"text": b, "scores": dict(empty)}},
        "preferred": "", "rationale": "",
    }


def assess(example: dict, rubric: dict) -> dict:
    """Score both responses and flag where the reviewer disagrees with the rubric."""
    for field in ("reviewer", "rationale"):
        if not example.get(field, "").strip():
            raise ValueError(f"{example['id']}: '{field}' is required")
    if example["preferred"] not in {"A", "B", "tie"}:
        raise ValueError(f"{example['id']}: preferred must be A, B or tie")
    totals = {k: overall(r["scores"], rubric) for k, r in example["responses"].items()}
    computed = preference(totals["A"], totals["B"], rubric)
    return {"totals": totals, "computed": computed, "agrees": computed == example["preferred"]}


def render(examples: list[dict], rubric: dict) -> str:
    lines = ["# Evaluation report", "",
             "| ID | Category | A | B | Reviewer prefers | Rubric prefers | Reviewer |",
             "|---|---|---|---|---|---|---|"]
    details, disagreements = [], 0
    for example in examples:
        result = assess(example, rubric)
        disagreements += not result["agrees"]
        t = result["totals"]
        lines.append(f"| {example['id']} | {example.get('category', '')} | {t['A']} | {t['B']} | "
                     f"{example['preferred']} | {result['computed']} | {example['reviewer']} |")
        details += [f"## {example['id']}", "", f"**Prompt:** {example['prompt']}", ""]
        for label, response in example["responses"].items():
            details += [f"**Response {label}** ({t[label]}): {response['text']}", ""]
        details += [f"**Rationale:** {example['rationale']}", ""]
    lines += ["", f"{len(examples)} examples; {disagreements} reviewer/rubric disagreements.", ""]
    return "\n".join(lines + details)
