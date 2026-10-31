"""Bounded source archives, exact revision receipts and automatic temporary cleanup."""

import argparse
import hashlib
from importlib.metadata import version
import io
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile


def archive(repository, destination):
    data = subprocess.check_output(["git", "archive", "HEAD"], cwd=repository)
    with tarfile.open(fileobj=io.BytesIO(data)) as stream:
        stream.extractall(destination, filter="data")
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--contracts-repo", type=Path, required=True)
    parser.add_argument("--dependency-site", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    contracts = args.contracts_repo.resolve()
    sys.path[:0] = [str(root / "src")]
    sys.path.append(str(args.dependency_site))
    from objectives_oversight.io import write
    assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=root).strip(), "commit_before_source_export"
    with tempfile.TemporaryDirectory(prefix="ai04-source-export-") as temp:
        scratch = Path(temp)
        exported, dependency = scratch / "project", scratch / "contracts"
        exported.mkdir(); dependency.mkdir()
        source_hash, dependency_hash = archive(root, exported), archive(contracts, dependency)
        completed = subprocess.run([sys.executable, "-I", "-B", str(exported / "scripts/isolated_check.py"),
            "--contracts-src", str(dependency / "src"), "--dependency-site", str(args.dependency_site.resolve())],
            cwd=exported, capture_output=True, text=True, timeout=120)
        def portable(text):
            for original, replacement in [(str(scratch.resolve()), "<source-export>"), (str(scratch), "<source-export>"),
                (str(root), "<source-repository>"), (str(contracts), "<contracts-repository>"),
                (str(args.dependency_site.resolve()), "<existing-dependencies>"), (sys.base_prefix, "<python-base>")]:
                text = text.replace(original, replacement)
            return text
        stdout, stderr = portable(completed.stdout), portable(completed.stderr)
    receipt = {"status": "PASS" if completed.returncode == 0 else "FAIL", "returncode": completed.returncode,
        "source_revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
        "contracts_revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=contracts, text=True).strip(),
        "source_archive_sha256": source_hash, "contracts_archive_sha256": dependency_hash,
        "python": sys.version, "dependencies": {p: version(p) for p in ["attrs", "jsonschema", "referencing", "rpds-py", "jsonschema-specifications"]},
        "fresh_installation": False, "network": "disabled", "temporary_resources_removed": True,
        "stdout": stdout, "stderr": stderr}
    write(args.receipt, receipt)
    print({k: v for k, v in receipt.items() if k not in ["stdout", "stderr"]})
    if completed.returncode:
        print(stderr)
        raise SystemExit(completed.returncode)


if __name__ == "__main__":
    main()
