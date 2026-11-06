"""Load packaged schemas. Runtime validation remains the caller's responsibility."""
import json
from importlib.resources import files

_NAMES = ("task-v1", "plan-v1", "receipt-v1", "outcome-v1")

def contract_names():
    return _NAMES

def load_schema(name):
    if name not in _NAMES:
        raise ValueError("unsupported contract name")
    data = files("argus_sdk").joinpath("schemas", name + ".schema.json").read_text(encoding="utf-8")
    return json.loads(data)
