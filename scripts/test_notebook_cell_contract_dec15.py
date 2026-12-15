"""Notebook cell validation edge cases."""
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

def code_cell(identifier="c1", source="x=1"):
    return {"cell_type":"code","id":identifier,"source":source,"outputs":[],"execution_count":None}

class CellContractTests(unittest.TestCase):
    def test_rejects_duplicate_ids_across_cell_types(self):
        with self.assertRaisesRegex(ValueError,"duplicate cell ID"):
            run({"nbformat":4,"nbformat_minor":5,"cells":[code_cell(),{"cell_type":"markdown","id":"c1","source":"notes"}]})
    def test_rejects_non_string_source_items(self):
        with self.assertRaisesRegex(ValueError,"Invalid source"):
            run({"nbformat":4,"nbformat_minor":5,"cells":[code_cell(source=["valid",7])]})
    def test_rejects_unknown_cell_type(self):
        with self.assertRaisesRegex(ValueError,"Invalid cell type"):
            run({"nbformat":4,"nbformat_minor":5,"cells":[{"cell_type":"widget","source":""}]})

if __name__ == "__main__": unittest.main()