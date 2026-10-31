"""Run against optional existing read-only dependencies, after the standard library."""

import argparse
from pathlib import Path
import runpy
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dependency-site", type=Path)
    parser.add_argument("module")
    parser.add_argument("arguments", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.dependency_site:
        sys.path.append(str(args.dependency_site.resolve()))
    root = Path(__file__).resolve().parents[1]
    sys.path[:0] = [str(root / "src"), str(root), str(root / "experiments")]
    sys.argv = [args.module, *args.arguments]
    runpy.run_module(args.module, run_name="__main__")


if __name__ == "__main__":
    main()
