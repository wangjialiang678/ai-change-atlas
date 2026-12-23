"""Public regression checks for the Atlas build and offline discovery tools.

Run from the repository root with ``python -m unittest discover -s tests``.
Each test works on a temporary copy so generated output and discovery state do
not touch the checkout.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit


REPO_ROOT = Path(__file__).resolve().parents[1]
PUBLIC_PAGES = (
    "README.md",
    "sources.md",
    "podcasts.md",
    "atlas/README.md",
)


def copy_repository(parent: Path) -> Path:
    """Copy the repository without private local notes or Git metadata."""
    destination = parent / "project"

    def ignore(_directory: str, names: list[str]) -> set[str]:
        return {name for name in names if name in {".git", "local", ".cache"}}

    shutil.copytree(REPO_ROOT, destination, ignore=ignore)
    return destination


def write_index(project: Path, records: list[dict[str, object]]) -> None:
    content = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records)
    (project / "index.jsonl").write_text(content, encoding="utf-8")


def run_tool(project: Path, script: str, *arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(project / script), *arguments],
        cwd=str(project),
        text=True,
        capture_output=True,
        check=False,
    )


def sample_records() -> list[dict[str, object]]:
    return [
        {
            "id": 1,
            "title": "Agency in Practice",
            "by": "A. Researcher",
            "date": "2025-11-03",
            "original": "https://example.test/agency?ref=atlas",
            "topic": "agency",
            "guide": "A short guide to the argument.",
            "desc": "A public description of agency.",
            "scope": "Full article.",
        },
        {
            "id": 100,
            "title": "How Teams Learn",
            "by": "B. Host",
            "date": "2025-11-04",
            "original": "https://example.test/episodes/teams",
            "topic": "learning",
            "guide": "A public guide to the conversation.",
            "desc": "A conversation about teams.",
            "scope": "Full episode.",
            "show": "Example Conversations",
        },
        {
            "id": 101,
            "title": "Learning by Building",
            "by": "C. Builder",
            "date": "2025-11-05",
            "original": "https://example.test/learning/building",
            "topic": "learning",
            "guide": "A public guide to the essay.",
            "desc": "A description of learning through practice.",
            "scope": "Full article.",
            "also": {"related": "https://example.test/related"},
            "added": "2025-11-06",
        },
    ]


def write_rss(path: Path, items: list[tuple[str, str, str]]) -> None:
    entries = []
    for title, url, pub_date in items:
        entries.append(
            "<item><title>{}</title><link>{}</link><guid>{}</guid>"
            "<pubDate>{}</pubDate></item>".format(title, url, url, pub_date)
        )
    xml = "<?xml version=\"1.0\"?><rss version=\"2.0\"><channel>" + "".join(entries) + "</channel></rss>"
    path.write_text(xml, encoding="utf-8")


class BuildPublicOutputTests(unittest.TestCase):
    def test_build_outputs_are_stable_public_and_linked_with_anchors(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = copy_repository(Path(temporary))
            write_index(project, sample_records())
            for topic_page in (project / "atlas").glob("*.md"):
                if topic_page.name != "README.md":
                    topic_page.unlink()

            result = run_tool(project, "tools/build.py")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

            expected_pages = set(PUBLIC_PAGES)
            expected_pages.update({"atlas/agency.md", "atlas/learning.md"})
            for relative in sorted(expected_pages):
                self.assertTrue((project / relative).is_file(), relative)

            public_text = "\n".join(
                (project / relative).read_text(encoding="utf-8")
                for relative in sorted(expected_pages)
            )
            sources_text = (project / "sources.md").read_text(encoding="utf-8")
            for source_id in ("s01", "s100", "s101"):
                with self.subTest(anchor=source_id):
                    self.assertRegex(sources_text, r'<a\s+id="{}"(?:\s[^>]*)?>'.format(source_id))

            for record in sample_records():
                original = str(record["original"])
                parts = urlsplit(original)
                with self.subTest(url=original):
                    self.assertIn(parts.scheme, {"http", "https"})
                    self.assertTrue(parts.netloc)
                    self.assertIn(original, public_text)

            self.assertIn("Agency in Practice", sources_text)
            self.assertIn("How Teams Learn", (project / "podcasts.md").read_text(encoding="utf-8"))
            self.assertNotRegex(public_text, r"(?i)(?:^|[\s(])(?:local|\.cache)/")
            self.assertNotRegex(public_text, r"/(?:Users|home|private/tmp)/")

            generated = sorted(
                path.relative_to(project).as_posix()
                for path in project.glob("atlas/*.md")
                if path.name != "README.md"
            )
            self.assertEqual(generated, ["atlas/agency.md", "atlas/learning.md"])
            first_output = {relative: (project / relative).read_bytes() for relative in expected_pages}

            repeated = run_tool(project, "tools/build.py")
            self.assertEqual(repeated.returncode, 0, repeated.stdout + repeated.stderr)
            for relative, contents in first_output.items():
                with self.subTest(page=relative):
                    self.assertEqual((project / relative).read_bytes(), contents)

    def test_build_does_not_emit_duplicate_source_anchors(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = copy_repository(Path(temporary))
            duplicate = sample_records()[0]
            write_index(project, [duplicate, dict(duplicate)])

            result = run_tool(project, "tools/build.py")
            if result.returncode == 0:
                sources_text = (project / "sources.md").read_text(encoding="utf-8")
                anchors = re.findall(r'<a\s+id="(s\d+)"', sources_text)
                self.assertEqual(anchors, ["s01"])
                self.assertEqual(sources_text.count("Agency in Practice"), 1)
            else:
                diagnostic = (result.stdout + result.stderr).lower()
                self.assertTrue(
                    any(word in diagnostic for word in ("duplicate", "duplicated", "重复", "冲突", "unique id"))
                )


class DiscoverOfflineTests(unittest.TestCase):
    def prepare_project(self, temporary: str) -> tuple[Path, Path]:
        project = copy_repository(Path(temporary))
        fixture_dir = Path(temporary) / "feeds"
        fixture_dir.mkdir()
        feeds = [
            {"id": "mollick", "name": "Mollick", "url": "https://feeds.test/mollick.xml"},
            {"id": "dwarkesh", "name": "Dwarkesh", "url": "https://feeds.test/dwarkesh.xml"},
        ]
        (fixture_dir / "feeds.json").write_text(json.dumps(feeds), encoding="utf-8")
        return project, fixture_dir

    def discover(self, project: Path, fixture_dir: Path) -> subprocess.CompletedProcess[str]:
        return run_tool(
            project,
            "tools/discover.py",
            "--fixture-dir",
            str(fixture_dir),
            "--source",
            "mollick",
            "--source",
            "dwarkesh",
        )

    @staticmethod
    def read_jsonl(path: Path) -> list[dict[str, object]]:
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

    def test_first_discovery_and_rerun_are_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project, fixture_dir = self.prepare_project(temporary)
            write_rss(
                fixture_dir / "mollick.xml",
                [("Mollick item", "https://example.test/mollick-one", "Mon, 01 Dec 2025 00:00:00 +0000")],
            )
            write_rss(
                fixture_dir / "dwarkesh.xml",
                [("Dwarkesh item", "https://example.test/dwarkesh-one", "Tue, 02 Dec 2025 00:00:00 +0000")],
            )

            first = self.discover(project, fixture_dir)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            inbox_path = project / ".cache/atlas/inbox.jsonl"
            state_path = project / ".cache/atlas/state.json"
            self.assertTrue(inbox_path.is_file())
            self.assertTrue(state_path.is_file())
            first_rows = self.read_jsonl(inbox_path)
            self.assertEqual(len(first_rows), 2)
            for row in first_rows:
                self.assertEqual(set(row), {"source", "title", "url", "date"})
                self.assertTrue(row["source"])
                self.assertTrue(row["title"])
                self.assertTrue(row["url"])
                self.assertTrue(row["date"])

            second = self.discover(project, fixture_dir)
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            self.assertEqual(self.read_jsonl(inbox_path), first_rows)

    def test_index_url_and_video_id_are_excluded(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project, fixture_dir = self.prepare_project(temporary)
            write_index(
                project,
                [
                    {
                        "id": 1,
                        "title": "Already indexed URL",
                        "by": "Example",
                        "date": "2025-01-01",
                        "original": "https://example.test/already-indexed",
                        "topic": "agency",
                        "guide": "Guide",
                        "desc": "Description",
                        "scope": "Full article.",
                    },
                    {
                        "id": 2,
                        "title": "Already indexed video",
                        "by": "Example",
                        "date": "2025-01-02",
                        "original": "https://www.youtube.com/watch?v=AbCdEf12345",
                        "topic": "learning",
                        "guide": "Guide",
                        "desc": "Description",
                        "scope": "Full episode.",
                    },
                ],
            )
            write_rss(
                fixture_dir / "mollick.xml",
                [
                    ("Duplicate URL", "https://example.test/already-indexed", "Mon, 01 Dec 2025 00:00:00 +0000"),
                    ("New item", "https://example.test/new-item", "Tue, 02 Dec 2025 00:00:00 +0000"),
                ],
            )
            write_rss(
                fixture_dir / "dwarkesh.xml",
                [
                    ("Duplicate video", "https://youtu.be/AbCdEf12345?t=30", "Wed, 03 Dec 2025 00:00:00 +0000")
                ],
            )

            result = self.discover(project, fixture_dir)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            rows = self.read_jsonl(project / ".cache/atlas/inbox.jsonl")
            self.assertEqual([row["url"] for row in rows], ["https://example.test/new-item"])

    def test_one_source_error_keeps_old_state_and_recovers(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project, fixture_dir = self.prepare_project(temporary)
            valid_date = "Mon, 01 Dec 2025 00:00:00 +0000"
            write_rss(fixture_dir / "mollick.xml", [("Initial Mollick", "https://example.test/m-1", valid_date)])
            write_rss(fixture_dir / "dwarkesh.xml", [("Initial Dwarkesh", "https://example.test/d-1", valid_date)])

            initial = self.discover(project, fixture_dir)
            self.assertEqual(initial.returncode, 0, initial.stdout + initial.stderr)
            state_path = project / ".cache/atlas/state.json"
            inbox_path = project / ".cache/atlas/inbox.jsonl"
            previous_state = json.loads(state_path.read_text(encoding="utf-8"))

            write_rss(fixture_dir / "mollick.xml", [("New Mollick", "https://example.test/m-2", valid_date)])
            (fixture_dir / "dwarkesh.xml").write_text("<rss><channel><item>", encoding="utf-8")
            failed = self.discover(project, fixture_dir)
            self.assertEqual(failed.returncode, 1, failed.stdout + failed.stderr)
            failed_state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(failed_state["dwarkesh"]["success"], previous_state["dwarkesh"]["success"])
            self.assertEqual(failed_state["dwarkesh"]["seen"], previous_state["dwarkesh"]["seen"])
            self.assertIn("error", failed_state["dwarkesh"])
            self.assertIn("example.test/m-2", failed_state["mollick"]["seen"])
            self.assertNotEqual(failed_state["mollick"]["seen"], previous_state["mollick"]["seen"])
            self.assertIn("https://example.test/m-2", [row["url"] for row in self.read_jsonl(inbox_path)])

            write_rss(fixture_dir / "dwarkesh.xml", [("Recovered Dwarkesh", "https://example.test/d-2", valid_date)])
            recovered = self.discover(project, fixture_dir)
            self.assertEqual(recovered.returncode, 0, recovered.stdout + recovered.stderr)
            recovered_state = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertNotIn("error", recovered_state["dwarkesh"])
            self.assertIn("example.test/d-2", recovered_state["dwarkesh"]["seen"])
            self.assertIn("example.test/m-2", recovered_state["mollick"]["seen"])
            recovered_rows = self.read_jsonl(inbox_path)
            recovered_urls = [row["url"] for row in recovered_rows]
            self.assertIn("https://example.test/m-2", recovered_urls)
            self.assertIn("https://example.test/d-2", recovered_urls)


if __name__ == "__main__":
    unittest.main()
