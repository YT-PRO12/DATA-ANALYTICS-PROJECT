"""Notebook format and code-cell metadata boundary checks."""
import json, tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_notebook import validate_notebook

def run(payload):
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/"fixture.ipynb"
        path.write_text(json.dumps(payload),encoding="utf-8")
        return validate_notebook(path)

def cell(count):
    return {"cell_type":"code","source":"x=1","outputs":[],"execution_count":count}

class MetadataContractTests(unittest.TestCase):
    def test_rejects_boolean_float_and_negative_execution_counts(self):
        for value in (True, False, 1.5, -1, "1"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                run({"nbformat":4,"nbformat_minor":5,"cells":[cell(value)]})
    def test_rejects_boolean_and_negative_minor_versions(self):
        for value in (True, -1, 1.0, "5"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                run({"nbformat":4,"nbformat_minor":value,"cells":[cell(None)]})
    def test_accepts_unexecuted_code_cell(self):
        self.assertEqual(run({"nbformat":4,"nbformat_minor":5,"cells":[cell(None)]}),1)

if __name__ == "__main__": unittest.main()