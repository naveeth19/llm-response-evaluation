"""llmeval: create review templates and report on completed reviews."""

import argparse
import json
import sys
from pathlib import Path

from .review import blank_review, render
from .scoring import load_rubric


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="llmeval", description=__doc__)
    parser.add_argument("--rubric", type=Path, default=Path("data/rubric.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("template", help="write a blank review")
    for flag in ("--id", "--prompt", "--a", "--b"):
        new.add_argument(flag, required=True)
    new.add_argument("--out", type=Path, required=True)
    report = commands.add_parser("report", help="report on a review file or list")
    report.add_argument("reviews", type=Path)
    report.add_argument("--out", type=Path)
    args = parser.parse_args(argv)

    try:
        rubric = load_rubric(args.rubric)
        if args.command == "template":
            review = blank_review(args.id, args.prompt, args.a, args.b, rubric)
            with args.out.open("x") as handle:  # never overwrite a completed review
                json.dump(review, handle, indent=2)
            return 0
        data = json.loads(args.reviews.read_text())
        text = render(data if isinstance(data, list) else [data], rubric)
    except (OSError, ValueError, KeyError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    if args.out:
        args.out.write_text(text)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
