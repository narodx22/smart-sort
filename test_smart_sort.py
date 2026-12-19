import tempfile
import unittest
from pathlib import Path

from smart_sort import category_for, sort_directory


class SmartSortTests(unittest.TestCase):
    def test_category_for(self):
        self.assertEqual(category_for(Path("photo.JPG")), "images")
        self.assertEqual(category_for(Path("report.pdf")), "documents")
        self.assertEqual(category_for(Path("archive.tar.gz")), "archives")
        self.assertEqual(category_for(Path("unknown.xyz")), "other")

    def test_dry_run_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sample = root / "notes.txt"
            sample.write_text("hello", encoding="utf-8")

            moves = sort_directory(root, dry_run=True)
            self.assertEqual(len(moves), 1)
            self.assertTrue(sample.exists())
            self.assertFalse((root / "documents").exists())

    def test_sort_handles_collisions_and_skips_hidden(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.png").write_text("1", encoding="utf-8")
            (root / ".env").write_text("SECRET=1", encoding="utf-8")
            images = root / "images"
            images.mkdir()
            (images / "a.png").write_text("existing", encoding="utf-8")

            moves = sort_directory(root, dry_run=False)
            self.assertEqual(len(moves), 1)
            self.assertTrue((images / "a.png").exists())
            self.assertTrue((images / "a_1.png").exists())
            self.assertTrue((root / ".env").exists())


if __name__ == "__main__":
    unittest.main()
