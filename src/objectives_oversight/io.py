"""Strict JSON and content-addressed local research records."""

import hashlib
import json
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate_json_key:" + key)
        result[key] = value
    return result


def read(path):
    def invalid(value):
        raise ValueError("nonfinite_json_number:" + value)
    return json.loads(Path(path).read_text(), object_pairs_hook=_pairs, parse_constant=invalid)


def write(path, value, *, compact=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x") as stream:
        stream.write(json.dumps(value, sort_keys=True, indent=None if compact else 2, allow_nan=False) + "\n")
