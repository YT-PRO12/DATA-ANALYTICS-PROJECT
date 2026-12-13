"""Regression coverage for notebook format and code-cell metadata validation."""
import json
import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_notebook import validate_notebook


def write_notebook(folder, payload):
    path = Path(folder) / "fixture.ipynb"
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


class NotebookValidatorHardeningTests(unittest.TestCase):
    def test_accepts_valid_notebook_with_unexecuted_code_cell(self):
        payload = {"nbformat": 4, "nbformat_minor": 5, "cells": [
            {"cell_type": "code", "id": "cell-a", "source": ["print(1)"],
             "outputs": [], "execution_count": None}
        ]}
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(validate_notebook(write_notebook(folder, payload)), 1)

    def test_rejects_invalid_minor_version_and_execution_counter(self):
        base = {"nbformat": 4, "nbformat_minor": 5, "cells": [
            {"cell_type": "code", "id": "cell-a", "source": [], "outputs": [], "execution_count": 1}
        ]}
        invalid_payloads = []
        for minor in (-1, True, 5.0):
            invalid_payloads.append({**base, "nbformat_minor": minor})
        for counter in (-1, True, 1.5, "1"):
            cell = {**base["cells"][0], "execution_count": counter}
            invalid_payloads.append({**base, "cells": [cell]})
        with tempfile.TemporaryDirectory() as folder:
            for index, payload in enumerate(invalid_payloads):
                with self.subTest(index=index):
                    with self.assertRaises(ValueError):
                        validate_notebook(write_notebook(folder, payload))

    def test_rejects_duplicate_cell_identifiers(self):
        payload = {"nbformat": 4, "nbformat_minor": 5, "cells": [
            {"cell_type": "code", "id": "same", "source": "", "outputs": [], "execution_count": None},
            {"cell_type": "markdown", "id": "same", "source": "notes"},
        ]}
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, "duplicate cell ID"):
                validate_notebook(write_notebook(folder, payload))


if __name__ == "__main__":
    unittest.main()
