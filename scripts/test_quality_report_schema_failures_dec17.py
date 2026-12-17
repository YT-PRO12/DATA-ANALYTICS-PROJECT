"""Malformed notebook metadata must fail with a predictable exception."""
import json
import tempfile
import unittest
from pathlib import Path

from notebook_quality_report import quality_report

class NotebookQualityFailureTests(unittest.TestCase):
    def write_payload(self, folder, payload):
        path = Path(folder) / "candidate.ipynb"
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def test_rejects_wrong_notebook_version_and_non_list_cells(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(ValueError, "version 4"):
                quality_report(self.write_payload(folder, {"nbformat": 3, "cells": []}))
            with self.assertRaisesRegex(ValueError, "cells list"):
                quality_report(self.write_payload(folder, {"nbformat": 4, "cells": {}}))

    def test_reports_json_parse_errors_instead_of_silently_accepting_them(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "broken.ipynb"
            path.write_text("{broken", encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                quality_report(path)

if __name__ == "__main__":
    unittest.main()