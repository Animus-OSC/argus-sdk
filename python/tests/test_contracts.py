import hashlib
import io
import json
import runpy
import tempfile
import unittest
from contextlib import redirect_stdout
from importlib.resources import files
from pathlib import Path
from unittest.mock import patch

import argus_sdk
from argus_sdk import contract_names, load_schema

ROOT = Path(__file__).resolve().parents[2]
LEGACY = ("task-v1", "plan-v1", "receipt-v1", "outcome-v1")
NAMES = LEGACY + ("audit-plan-v1", "audit-results-v1")
LOCK_SHA256 = "80bfcbe0e8cc70f8a53d252a24260b27747b141b8c558f43eb3c6524adc359c3"


class ContractTests(unittest.TestCase):
    def test_registry_and_exact_content(self):
        package = files("argus_sdk")
        raw = package.joinpath("contracts.lock.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), LOCK_SHA256)
        self.assertEqual(raw, (ROOT / "contracts.lock.json").read_bytes())
        registry = json.loads(raw)
        self.assertEqual(registry["sdk_version"], argus_sdk.__version__)
        self.assertEqual(contract_names(), NAMES)
        expected = [name + ".schema.json" for name in NAMES]
        self.assertEqual(list(registry["sha256"]), expected)
        schemas = package.joinpath("schemas")
        self.assertCountEqual([p.name for p in schemas.iterdir() if p.is_file()], expected)
        for name, filename in zip(NAMES, expected):
            with self.subTest(name=name):
                data = schemas.joinpath(filename).read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), registry["sha256"][filename])
                schema = load_schema(name)
                self.assertEqual(schema, json.loads(data))
                self.assertEqual(schema["type"], "object")
                self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")

    def test_versions_and_order(self):
        self.assertEqual(contract_names()[:4], LEGACY)
        for name in ("task", "plan", "audit-plan", "audit-results"):
            properties = load_schema(name + "-v1")["properties"]
            self.assertEqual(properties["version"]["const"], f"argus.{name}/v1")
        operation = load_schema("plan-v1")["properties"]["operations"]["items"]
        self.assertEqual(operation["properties"]["id"]["const"], "synthetic-python-unit/v1")
        outcome = load_schema("outcome-v1")
        self.assertEqual(outcome["properties"]["evidence"]["$ref"], "receipt-v1.schema.json")

    def test_receipt_exit_code_remains_non_nullable_integer(self):
        receipt = load_schema("receipt-v1")["properties"]["receipt"]["properties"]
        self.assertEqual(receipt["version"]["const"], "argus.receipt/v1")
        self.assertEqual(receipt["observation"]["properties"]["exit_code"]["type"], "integer")

    def test_unapproved_paths_are_rejected(self):
        for name in ("../receipt-v1", "/etc/passwd", "TASK-V1", "", None, "task-v2", "audit-v1"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                load_schema(name)

    def test_data_is_fresh(self):
        load_schema("audit-results-v1").clear()
        self.assertIn("properties", load_schema("audit-results-v1"))

    def test_single_byte_change_even_as_whitespace(self):
        package = files("argus_sdk")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "contracts.lock.json").write_bytes(package.joinpath("contracts.lock.json").read_bytes())
            filename = "task-v1.schema.json"
            (root / "schemas").mkdir()
            raw = package.joinpath("schemas").joinpath(filename).read_bytes()
            (root / "schemas" / filename).write_bytes(raw[:-1] + b" ")
            with patch("argus_sdk.contracts.resources.files", return_value=root):
                with self.assertRaisesRegex(ValueError, "checksum"):
                    load_schema("task-v1")

    def test_cli(self):
        output = io.StringIO()
        with redirect_stdout(output):
            runpy.run_module("argus_sdk", run_name="__main__")
        result = json.loads(output.getvalue())
        self.assertEqual(result["sdk"], "0.2.0")
        self.assertEqual(result["sdk"], argus_sdk.__version__)
        self.assertEqual(result["contracts"], list(NAMES))
        self.assertEqual(result["network_client"], "NOT_IMPLEMENTED")

    def test_notices(self):
        for name in ("LICENSE", "NOTICE"):
            self.assertEqual((ROOT / name).read_bytes(), (ROOT / "python" / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
