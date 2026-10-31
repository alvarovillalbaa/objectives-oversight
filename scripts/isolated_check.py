"""Verify gitless exports with existing dependencies and networking denied."""

import argparse
from pathlib import Path
import sys
import unittest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--contracts-src", type=Path, required=True)
    parser.add_argument("--dependency-site", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    sys.path[:0] = [str(root / "src"), str(root), str(root / "experiments"), str(args.contracts_src)]
    sys.path.append(str(args.dependency_site))
    def deny_network(event, arguments):
        if event in ["socket.__new__", "socket.connect", "socket.getaddrinfo"]:
            raise RuntimeError("network_disabled_in_isolated_check")
    sys.addaudithook(deny_network)
    import objectives_oversight, research_contracts
    assert Path(objectives_oversight.__file__).is_relative_to(root)
    assert Path(research_contracts.__file__).is_relative_to(args.contracts_src)
    tests = unittest.TextTestRunner().run(unittest.defaultTestLoader.discover(str(root / "tests/unit")))
    assert tests.wasSuccessful()
    from experiments.study import replay
    replay()
    from scripts.verify import verify
    receipt = verify()
    receipt.update({"tests": tests.testsRun, "network": "disabled", "fresh_installation": False})
    print(receipt)


if __name__ == "__main__":
    main()
