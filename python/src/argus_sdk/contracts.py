"""Load packaged schemas. Runtime validation remains the caller's responsibility."""
import hashlib
import json
from importlib import resources

_NAMES = ("task-v1", "plan-v1", "receipt-v1", "outcome-v1", "audit-plan-v1", "audit-results-v1")


def contract_names() -> tuple[str, ...]:
    """Return stable names with newly introduced contracts appended."""
    return _NAMES


def load_schema(name: str) -> dict:
    """Load a fresh document, checking for local corruption before decoding."""
    if type(name) is not str or name not in _NAMES:
        raise ValueError("unsupported contract name")
    package = resources.files("argus_sdk")
    expected = json.loads(package.joinpath("contracts.lock.json").read_bytes())["sha256"]
    filename = name + ".schema.json"
    raw = package.joinpath("schemas").joinpath(filename).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected.get(filename):
        raise ValueError("contract checksum mismatch")
    return json.loads(raw.decode("utf-8"))
