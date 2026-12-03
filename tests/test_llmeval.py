import json
from pathlib import Path

import pytest

from llmeval.cli import main
from llmeval.review import assess
from llmeval.scoring import load_rubric, overall, preference

ROOT = Path(__file__).resolve().parent.parent
RUBRIC = load_rubric(ROOT / "data" / "rubric.json")
EXAMPLES = json.loads((ROOT / "data" / "examples.json").read_text())


def scores(value=5, **changes):
    return {name: value for name in RUBRIC["dimensions"]} | changes


def test_extremes():
    assert overall(scores(5), RUBRIC) == 5.0
    assert overall(scores(1), RUBRIC) == 1.0


def test_critical_failure_caps_an_otherwise_strong_response():
    assert overall(scores(hallucination=2), RUBRIC) == 3.0


@pytest.mark.parametrize("bad", [0, 6, 3.5, "5", None, True])
def test_rejects_invalid_score(bad):
    with pytest.raises(ValueError):
        overall(scores(clarity=bad), RUBRIC)


def test_rejects_missing_dimension():
    incomplete = scores()
    del incomplete["clarity"]
    with pytest.raises(ValueError, match="clarity"):
        overall(incomplete, RUBRIC)


def test_tie_margin():
    assert preference(4.0, 4.25, RUBRIC) == "tie"
    assert preference(4.0, 4.5, RUBRIC) == "B"


def test_rubric_weights_must_sum_to_one(tmp_path):
    broken = json.loads((ROOT / "data" / "rubric.json").read_text())
    broken["dimensions"]["clarity"]["weight"] = 0.5
    path = tmp_path / "r.json"
    path.write_text(json.dumps(broken))
    with pytest.raises(ValueError, match="sum to 1"):
        load_rubric(path)


def test_twenty_examples_are_complete_and_disagreements_are_known():
    assert len(EXAMPLES) >= 20
    assert len({e["id"] for e in EXAMPLES}) == len(EXAMPLES)
    assert [e["id"] for e in EXAMPLES if not assess(e, RUBRIC)["agrees"]] == ["ex16"]


def test_blank_template_cannot_be_reported_or_overwritten(tmp_path, capsys):
    out = tmp_path / "review.json"
    rubric = ["--rubric", str(ROOT / "data" / "rubric.json")]
    command = rubric + ["template", "--id", "x", "--prompt", "p", "--a", "a", "--b", "b", "--out", str(out)]
    assert main(command) == 0
    assert main(command) == 1
    assert main(rubric + ["report", str(out)]) == 1
    assert "required" in capsys.readouterr().err
