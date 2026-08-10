import json
import os
import tempfile
import unittest
from pathlib import Path

from capture import capture_item, ensure_storage, load_capture_metadata


class CaptureTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.project_root = Path(self.temp_dir.name)

    def test_capture_note_creates_metadata_and_file(self):
        capture = capture_item("hello world", "note", project_root=self.project_root)
        self.assertTrue(capture["id"].startswith("capture_"))
        self.assertTrue(capture["timestamp"])
        self.assertEqual(capture["type"], "note")
        self.assertIn("hello world", capture["content"])

        metadata_path = self.project_root / "raw" / f"{capture['id']}.json"
        self.assertTrue(metadata_path.exists())

        saved = load_capture_metadata(capture["id"], project_root=self.project_root)
        self.assertEqual(saved["content"], "hello world")

    def test_ensure_storage_creates_required_directories(self):
        ensure_storage(project_root=self.project_root)
        self.assertTrue((self.project_root / "raw").exists())
        self.assertTrue((self.project_root / "wiki").exists())


if __name__ == "__main__":
    unittest.main()
