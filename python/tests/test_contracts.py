import unittest
from argus_sdk import contract_names, load_schema

class ContractTests(unittest.TestCase):
    def test_packaged_contracts_are_real_schema_objects(self):
        self.assertEqual(len(contract_names()), 4)
        for name in contract_names():
            schema = load_schema(name)
            self.assertEqual(schema["type"], "object")
            self.assertIn("$schema", schema)
    def test_receipt_exit_code_remains_non_nullable_integer(self):
        receipt = load_schema("receipt-v1")
        observation = receipt["properties"]["receipt"]["properties"]["observation"]
        self.assertEqual(observation["properties"]["exit_code"]["type"], "integer")
    def test_unapproved_paths_are_rejected(self):
        for name in ("../receipt-v1", "/etc/passwd", "TASK-V1", "", None):
            with self.assertRaises(ValueError):
                load_schema(name)

if __name__ == "__main__":
    unittest.main()
