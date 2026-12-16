"""Exercise accepted and rejected Jupyter notebook structure cases."""
import json
import tempfile
import unittest
from pathlib import Path

from validate_notebook import validate_notebook


class NotebookValidationContractTests(unittest.TestCase):
    def run_payload(self, payload):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "fixture.ipynb"
            path.write_text(json.dumps(payload), encoding="utf-8")
            return validate_notebook(path)

    def test_accepts_code_and_markdown_with_list_sources(self):
        payload = {
            "nbformat": 4,
            "nbformat_minor": 5,
            "cells": [
                {"cell_type": "markdown", "id": "intro", "source": ["# Title", "\nNotes"]},
                {"cell_type": "code", "id": "code-1", "source": ["print(1)"], "outputs": [], "execution_count": None},
            ],
        }
        self.assertEqual(self.run_payload(payload), 2)

    def test_rejects_noninteger_minor_versions_and_nonstring_source_lines(self):
        base = {"nbformat": 4, "nbformat_minor": 5, "cells": [
            {"cell_type": "code", "source": "x = 1", "outputs": [], "execution_count": None}
        ]}
        for minor in (True, -1, 1.0, "5"):
            with self.subTest(minor=minor), self.assertRaises(ValueError):
                self.run_payload({**base, "nbformat_minor": minor})
        bad_cell = {**base["cells"][0], "source": ["x = 1", 7]}
        with self.assertRaisesRegex(ValueError, "Invalid source"):
            self.run_payload({**base, "cells": [bad_cell]})

    def test_rejects_duplicate_cell_ids(self):
        cells = [
            {"cell_type": "markdown", "id": "same", "source": "intro"},
            {"cell_type": "code", "id": "same", "source": "", "outputs": [], "execution_count": None},
        ]
        with self.assertRaisesRegex(ValueError, "duplicate cell ID"):
            self.run_payload({"nbformat": 4, "nbformat_minor": 5, "cells": cells})

if __name__ == "__main__":
    unittest.main()