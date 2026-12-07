import tempfile
import unittest
from pathlib import Path
from build_index import build, discover, render

class BuildIndexTests(unittest.TestCase):
    def test_discovers_metadata_in_sorted_order_and_skips_generated_index(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "z.html").write_text('<title>Zed</title><meta name="description" content=" last tool ">', encoding="utf-8")
            (root / "a.html").write_text('<meta content="First" name="description"><title> Alpha\n tool </title>', encoding="utf-8")
            (root / "index.html").write_text('<title>Old</title><meta name="description" content="ignore">', encoding="utf-8")
            self.assertEqual(discover(root), [("a.html", "Alpha tool", "First"), ("z.html", "Zed", "last tool")])
    def test_requires_both_metadata_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "missing.html").write_text("<title>Only title</title>", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "needs a <title> and meta description"): discover(root)
    def test_escapes_metadata_and_links(self):
        page = render([('nested/a&b.html', '<Tools>', 'A "quoted" & useful tool')])
        self.assertIn('href="nested/a&amp;b.html"', page)
        self.assertIn('&lt;Tools&gt;', page)
        self.assertIn('A &quot;quoted&quot; &amp; useful tool', page)
    def test_build_writes_index_and_handles_empty_collection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            output = build(root)
            self.assertIn("No tools yet", output.read_text(encoding="utf-8"))
            (root / "index.html").write_text('<title>Old</title><meta name="description" content="old">', encoding="utf-8")
            (root / "counter.html").write_text('<title>Counter</title><meta name="description" content="Count things">', encoding="utf-8")
            build(root)
            page = output.read_text(encoding="utf-8")
            self.assertIn("counter.html", page)
            self.assertNotIn("Old", page)

if __name__ == "__main__": unittest.main()
