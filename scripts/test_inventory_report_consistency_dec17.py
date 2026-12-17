"""Keep offline notebook inventory and saved-output metrics consistent."""
import json
import tempfile
import unittest
from pathlib import Path

from notebook_inventory import inventory
from notebook_quality_report import quality_report

class NotebookReportConsistencyTests(unittest.TestCase):
    def test_all_cell_categories_are_counted_without_execution(self):
        payload = {"nbformat": 4, "cells": [
            {"cell_type": "markdown", "source": ["# Overview"]},
            {"cell_type": "raw", "source": ["raw text"]},
            {"cell_type": "code", "source": ["print(1)"], "execution_count": 1,
             "outputs": [{"output_type": "stream", "text": ["1"]}]},
            {"cell_type": "code", "source": ["raise ValueError()"], "execution_count": 2,
             "outputs": [{"output_type": "error", "ename": "ValueError"}]},
            {"cell_type": "code", "source": ["x = 1"], "execution_count": None, "outputs": []},
        ]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "fixture.ipynb"
            path.write_text(json.dumps(payload), encoding="utf-8")
            summary = inventory(path)
            quality = quality_report(path)
        self.assertEqual(summary["total_cells"], 5)
        self.assertEqual(summary["code_cells"], 3)
        self.assertEqual(summary["markdown_cells"], 1)
        self.assertEqual(summary["executed_code_cells"], 2)
        self.assertEqual(summary["code_cells_with_outputs"], 2)
        self.assertEqual(quality["unexecuted_code_cells"], 1)
        self.assertEqual(quality["cells_with_error_outputs"], 1)

    def test_empty_cell_list_is_reported_as_zero_not_as_an_execution(self):
        payload = {"nbformat": 4, "cells": []}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "empty.ipynb"
            path.write_text(json.dumps(payload), encoding="utf-8")
            self.assertEqual(inventory(path)["code_cells"], 0)
            self.assertEqual(quality_report(path)["cells_with_saved_outputs"], 0)

if __name__ == "__main__":
    unittest.main()