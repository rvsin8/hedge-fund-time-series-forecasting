import json
from pathlib import Path
import tempfile
import unittest

from audit_archive import audit


class ArchiveAuditTest(unittest.TestCase):
    def test_exact_archive_error_inventory(self):
        archive = Path(__file__).resolve().parents[1] / "notebooks/analysis.ipynb"
        result = audit(archive)
        self.assertEqual(result["cells"], 18)
        self.assertEqual(result["saved_errors"], [
            {"cell": 3, "type": "NameError"},
            {"cell": 4, "type": "NameError"},
            {"cell": 9, "type": "IndexError"},
        ])
        self.assertFalse(result["executed"])
        self.assertFalse(result["verified_model"])

    def test_never_runs_source(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "archive.ipynb"
            path.write_text(json.dumps({"cells": [{"cell_type": "code",
                "source": ["raise RuntimeError('must not execute')"],
                "execution_count": None, "outputs": []}]}))
            self.assertEqual(audit(path)["unexecuted_code_cells"], 1)
            self.assertEqual(audit(path)["saved_errors"], [])


if __name__ == "__main__":
    unittest.main()
