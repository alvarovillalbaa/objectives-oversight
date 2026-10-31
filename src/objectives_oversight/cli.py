"""Local strict-JSON interface; input data never becomes executable policy."""

import argparse
from datetime import datetime, timezone
from pathlib import Path

from .contracts import SCHEMAS
from .envelopes import artifact
from .evaluation import evaluate
from .io import read, write
from .routing import route


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("evaluate")
    run.add_argument("input", type=Path)
    run.add_argument("output", type=Path)
    schemas = sub.add_parser("schemas")
    schemas.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "schemas":
            args.output.mkdir(parents=True, exist_ok=False)
            for name, schema in SCHEMAS.items():
                write(args.output / (name + ".schema.json"), schema)
            return
        data = read(args.input)
        result = evaluate(data["trace"], data["objective"])
        decision = route({"evaluation": result, "reviews": data["reviews"], "usage": data["usage"], "tick": data["tick"]}, data["policy"])
        args.output.mkdir(parents=True, exist_ok=False)
        now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        artifact(args.output, "review-decision", decision, data["revision"], now)
        print(decision["proposed_action"] + ":" + decision["reason"])
    except (ValueError, KeyError, OSError) as error:
        parser.exit(2, str(error) + "\n")
