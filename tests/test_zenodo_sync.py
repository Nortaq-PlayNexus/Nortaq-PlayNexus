"""Regression tests for the Zenodo sync failure contract."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import zenodo_sync


class ZenodoSyncTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.readme = Path(self.temp_dir.name) / "README.md"
        self.readme.write_text("before\n" + zenodo_sync.BEGIN + "\nold\n" + zenodo_sync.END + "\nafter\n", encoding="utf-8")
        self.original_readme = zenodo_sync.README
        zenodo_sync.README = str(self.readme)

    def tearDown(self):
        zenodo_sync.README = self.original_readme
        self.temp_dir.cleanup()

    def test_fetch_failure_preserves_readme_and_returns_nonzero(self):
        original = self.readme.read_text(encoding="utf-8")
        stderr = io.StringIO()
        with patch.object(zenodo_sync, "fetch_all", side_effect=OSError("offline")):
            with contextlib.redirect_stderr(stderr):
                result = zenodo_sync.main()
        self.assertEqual(result, 2)
        self.assertEqual(self.readme.read_text(encoding="utf-8"), original)
        self.assertIn("sync status is degraded", stderr.getvalue())

    def test_empty_result_preserves_readme_and_returns_nonzero(self):
        original = self.readme.read_text(encoding="utf-8")
        stderr = io.StringIO()
        with patch.object(zenodo_sync, "fetch_all", return_value=[]):
            with contextlib.redirect_stderr(stderr):
                result = zenodo_sync.main()
        self.assertEqual(result, 2)
        self.assertEqual(self.readme.read_text(encoding="utf-8"), original)
        self.assertIn("sync status is degraded", stderr.getvalue())

    def test_missing_markers_returns_failure(self):
        self.readme.write_text("no markers", encoding="utf-8")
        stderr = io.StringIO()
        record = {"id": 123, "metadata": {"title": "Example", "doi": "10.5281/zenodo.123"}}
        with patch.object(zenodo_sync, "fetch_all", return_value=[record]):
            with contextlib.redirect_stderr(stderr):
                result = zenodo_sync.main()
        self.assertEqual(result, 1)
        self.assertEqual(self.readme.read_text(encoding="utf-8"), "no markers")

    def test_success_replaces_only_the_marked_block(self):
        record = {"id": 123, "metadata": {"title": "Example record", "doi": "10.5281/zenodo.123"}}
        with patch.object(zenodo_sync, "fetch_all", return_value=[record]):
            result = zenodo_sync.main()
        self.assertEqual(result, 0)
        updated = self.readme.read_text(encoding="utf-8")
        self.assertTrue(updated.startswith("before\n"))
        self.assertTrue(updated.endswith("\nafter\n"))
        self.assertIn("Example record", updated)
        self.assertIn("10.5281/zenodo.123", updated)


if __name__ == "__main__":
    unittest.main()
