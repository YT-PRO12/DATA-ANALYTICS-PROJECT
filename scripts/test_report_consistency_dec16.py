"""Cross-check the two read-only notebook summaries on synthetic cells."""
import json
import tempfile
import unittest
from pathlib import Path

from notebook_inventory import inventory
from notebook_quality_report import quality_report


class NotebookReportConsistencyTests(unittest.TestCase):
    def test_code_markdown_execution_and_error_counts(self):
        notebook = {
            "nbformat": 4,
            "cells": [
                {"cell_type": "markdown", "source": ["# Intro"]},
                {"cell_type": "code", "source": ["print(1)"], "execution_count": 1, "outputs": [{"output_type": "stream"}]},
                {"cell_type": "code", "source": ["raise ValueError()"], "execution_count": 2, "outputs": [{"output_type": "error"}]},
                {"cell_type": "code", "source": ["x = 3"], "execution_count": None, "outputs": []},
            ],
        }
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "fixture.ipynb"
            path.write_text(json.dumps(notebook), encoding="utf-8")
            self.assertEqual(inventory(path), {
                "total_cells": 4, "code_cells": 3, "markdown_cells": 1,
                "executed_code_cells": 2, "code_cells_with_outputs": 2,
            })
            self.assertEqual(quality_report(path), {
                "code_cells": 3, "unexecuted_code_cells": 1,
                "cells_with_error_outputs": 1, "cells_with_saved_outputs": 2,
            })

    def test_reports_return_zero_counts_for_empty_code_sections(self):
        notebook = {"nbformat": 4, "cells": [{"cell_type": "markdown", "source": "notes"}]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "markdown.ipynb"
            path.write_text(json.dumps(notebook), encoding="utf-8")
            self.assertEqual(inventory(path)["code_cells"], 0)
            self.assertEqual(quality_report(path)["cells_with_error_outputs"], 0)

if __name__ == "__main__":
    unittest.main()