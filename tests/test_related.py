"""Offline build checks for explicit related-source links."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def record(number, topic):
    return {
        "id": number,
        "title": f"Source {number}",
        "by": f"Author {number}",
        "date": "2026-12-20",
        "original": f"https://example.test/articles/{number}",
        "topic": topic,
        "guide": f"Guide {number}",
        "desc": f"Description {number}",
        "scope": "Full article",
    }


class RelatedBuildTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = Path(temporary.name) / "project"
        (self.project / "tools").mkdir(parents=True)
        # Only copy build inputs. Generated pages never touch the checkout.
        for name in ("build.py", "discover.py", "topics.json", "reading.md.in"):
            shutil.copy2(ROOT / "tools" / name, self.project / "tools" / name)

    def build(self, rows):
        (self.project / "index.jsonl").write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
            encoding="utf-8",
        )
        return subprocess.run(
            [sys.executable, "-B", str(self.project / "tools" / "build.py")],
            cwd=self.project,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_related_links_appear_at_both_sources_across_topics(self):
        first = dict(record(1, "agency"), related=[2])
        second = record(2, "learning")
        result = self.build([first, second])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        agency = (self.project / "atlas" / "agency.md").read_text(encoding="utf-8")
        learning = (self.project / "atlas" / "learning.md").read_text(encoding="utf-8")
        self.assertIn('<a id="s01"></a>', agency)
        self.assertIn('<a id="s02"></a>', learning)
        self.assertIn("learning.md#s02", agency.split('<a id="s01"></a>', 1)[1])
        self.assertIn("agency.md#s01", learning.split('<a id="s02"></a>', 1)[1])

    def test_invalid_related_ids_are_rejected(self):
        for related in ([1], [99], [2, 2]):
            with self.subTest(related=related):
                result = self.build([dict(record(1, "agency"), related=related), record(2, "learning")])
                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_duplicate_record_ids_are_rejected(self):
        result = self.build([record(1, "agency"), record(1, "learning")])
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
