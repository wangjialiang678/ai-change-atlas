"""Offline integration checks for the daily Atlas workflow.

Each case creates a minimal temporary repository. No checkout cache, network,
build step, or non-standard library is needed.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape


REPO_ROOT = Path(__file__).resolve().parents[1]
FEEDS = [
    {"id": "alpha", "name": "Alpha", "url": "https://feeds.test/alpha.xml"},
    {"id": "beta", "name": "Beta", "url": "https://feeds.test/beta.xml"},
]


def read_rows(path: Path) -> list[dict[str, object]]:
    if not path.exists():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
        encoding="utf-8",
    )


class DailyWorkflowTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        base = Path(self.temporary.name)
        self.project = base / "project"
        self.fixtures = base / "feeds"
        (self.project / "tools").mkdir(parents=True)
        self.fixtures.mkdir()
        for script in ("daily.py", "discover.py"):
            shutil.copy2(REPO_ROOT / "tools" / script, self.project / "tools" / script)
        (self.project / "feeds.json").write_text(json.dumps(FEEDS), encoding="utf-8")
        (self.project / "index.jsonl").write_text("", encoding="utf-8")
        self.inbox = self.project / ".cache/atlas/inbox.jsonl"
        self.brief = self.project / ".cache/atlas/brief.jsonl"
        self.state = self.project / ".cache/atlas/state.json"
        self.status = self.project / "local/STATUS.md"
        self.review = self.project / "local/reviewed" / (date.today().isoformat() + "-daily.jsonl")
        for source in ("alpha", "beta"):
            self.write_feed(source, "first")

    def write_feed(self, source: str, suffix: str) -> str:
        url = "https://example.test/{}/{}".format(source, suffix)
        xml = (
            "<rss version=\"2.0\"><channel><item>"
            "<title>{}</title><link>{}</link>"
            "<pubDate>Mon, 01 Jan 2024 00:00:00 GMT</pubDate>"
            "</item></channel></rss>"
        ).format(escape(source + " " + suffix), escape(url))
        (self.fixtures / (source + ".xml")).write_text(xml, encoding="utf-8")
        return url

    def run_script(self, script: str, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-B", str(self.project / "tools" / script), *args],
            cwd=str(self.project),
            capture_output=True,
            text=True,
            check=False,
        )

    def daily(self, action: str) -> subprocess.CompletedProcess[str]:
        return self.run_script("daily.py", action)

    def discover(self) -> subprocess.CompletedProcess[str]:
        return self.run_script("discover.py", "--fixture-dir", str(self.fixtures), "--brief", "3")

    def assert_ok(self, result: subprocess.CompletedProcess[str]) -> None:
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def assert_blocked(self, result: subprocess.CompletedProcess[str]) -> None:
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def begin(self) -> None:
        self.assert_ok(self.daily("begin"))
        self.assertTrue(self.status.is_file())
        self.assertTrue(self.status.read_text(encoding="utf-8").strip())
        self.assert_blocked(self.daily("check"))

    def review_urls(self, urls: list[str]) -> None:
        write_rows(self.review, [
            {"url": url, "why": "Reviewed and outside the current scope", "status": "skip"}
            for url in urls
        ])

    def test_failed_source_with_previous_success_cannot_finish(self) -> None:
        # Seed successful history, so a stale success cannot mask today's error.
        self.assert_ok(self.discover())
        previous = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertTrue(previous["beta"].get("success"))
        write_rows(self.inbox, [])
        write_rows(self.brief, [])
        for source in previous:
            previous[source]["checked"] = "2000-01-01T00:00:00+00:00"
            previous[source]["success"] = "2000-01-01T00:00:00+00:00"
        self.state.write_text(json.dumps(previous), encoding="utf-8")

        self.begin()
        new_url = self.write_feed("alpha", "new")
        (self.fixtures / "beta.xml").write_text("<broken", encoding="utf-8")
        self.assert_blocked(self.discover())
        state = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertTrue(state["beta"].get("success"))
        self.assertTrue(state["beta"].get("error"))
        self.review_urls([new_url])
        inbox_before = self.inbox.read_bytes()
        brief_before = self.brief.read_bytes()
        self.assert_blocked(self.daily("finish"))
        self.assert_blocked(self.daily("check"))
        self.assertEqual(self.inbox.read_bytes(), inbox_before)
        self.assertEqual(self.brief.read_bytes(), brief_before)

    def test_unreviewed_item_blocks_finish_and_preserves_queue(self) -> None:
        self.begin()
        self.assert_ok(self.discover())
        rows = read_rows(self.inbox)
        self.assertEqual(len(rows), 2)
        self.review_urls([str(rows[0]["url"])])
        inbox_before = self.inbox.read_bytes()
        brief_before = self.brief.read_bytes()
        self.assert_blocked(self.daily("finish"))
        self.assert_blocked(self.daily("check"))
        self.assertEqual(self.inbox.read_bytes(), inbox_before)
        self.assertEqual(self.brief.read_bytes(), brief_before)

    def test_complete_review_archives_and_clears_queue(self) -> None:
        self.begin()
        running_status = self.status.read_text(encoding="utf-8")
        self.assert_ok(self.discover())
        rows = read_rows(self.inbox)
        self.assertEqual(len(rows), 2)
        urls = {str(row["url"]) for row in rows}
        self.review_urls(sorted(urls))
        review_before = self.review.read_bytes()
        self.assert_ok(self.daily("finish"))
        self.assert_ok(self.daily("check"))
        self.assertEqual(read_rows(self.inbox), [])
        self.assertEqual(read_rows(self.brief), [])
        self.assertNotEqual(self.status.read_text(encoding="utf-8"), running_status)
        # The review file itself is the archive and must remain intact.
        self.assertEqual(self.review.read_bytes(), review_before)
        self.assertEqual({str(row["url"]) for row in read_rows(self.review)}, urls)

    def test_successful_zero_new_items_can_finish(self) -> None:
        # Previously discovered items have already been handled. A fresh,
        # successful fetch of the same feeds must count as a zero-new run.
        self.assert_ok(self.discover())
        self.assertEqual(len(read_rows(self.inbox)), 2)
        write_rows(self.inbox, [])
        write_rows(self.brief, [])
        state = json.loads(self.state.read_text(encoding="utf-8"))
        for source in state:
            state[source]["checked"] = "2000-01-01T00:00:00+00:00"
            state[source]["success"] = "2000-01-01T00:00:00+00:00"
        self.state.write_text(json.dumps(state), encoding="utf-8")

        self.begin()
        self.assert_ok(self.discover())
        self.assertEqual(read_rows(self.inbox), [])
        self.assertEqual(read_rows(self.brief), [])
        self.assert_ok(self.daily("finish"))
        self.assert_ok(self.daily("check"))


if __name__ == "__main__":
    unittest.main()
