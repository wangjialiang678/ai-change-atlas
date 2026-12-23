"""Rotation and inbox-retention checks for offline discovery briefs."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


def make_copy(parent: Path) -> Path:
    project = parent / "project"

    def ignore(_directory: str, names: list[str]) -> set[str]:
        return {name for name in names if name in {".git", "local", ".cache"}}

    shutil.copytree(REPO_ROOT, project, ignore=ignore)
    feeds = [
        {"id": "general", "name": "General Feed", "url": "https://feeds.test/general.xml"},
        {"id": "github-a", "name": "GitHub A", "url": "https://github.com/example-a/repo/commits.atom"},
        {"id": "github-b", "name": "GitHub B", "url": "https://github.com/example-b/repo/commits.atom"},
    ]
    (project / "feeds.json").write_text(json.dumps(feeds), encoding="utf-8")
    return project


def rss(items: list[tuple[str, str, str]]) -> str:
    entries = []
    for title, url, date in items:
        entries.append(
            "<item><title>{}</title><link>{}</link><guid>{}</guid>"
            "<pubDate>{}</pubDate></item>".format(title, url, url, date)
        )
    return "<?xml version=\"1.0\"?><rss><channel>{}</channel></rss>".format("".join(entries))


def atom_commits(owner: str, commits: list[tuple[str, str, str]]) -> str:
    entries = []
    for title, sha, date in commits:
        url = "https://github.com/{}/repo/commit/{}".format(owner, sha)
        entries.append(
            "<entry><title>{}</title><id>{}</id><link href=\"{}\"/>"
            "<published>{}</published></entry>".format(title, url, url, date)
        )
    return "<?xml version=\"1.0\"?><feed xmlns=\"http://www.w3.org/2005/Atom\">{}</feed>".format(
        "".join(entries)
    )


def run_brief(project: Path, fixture_dir: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            str(project / "tools/discover.py"),
            "--fixture-dir",
            str(fixture_dir),
            "--brief",
            "2",
        ],
        cwd=str(project),
        text=True,
        capture_output=True,
        check=False,
    )


def read_jsonl(path: Path) -> list[dict[str, object]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


class DiscoverBriefTests(unittest.TestCase):
    def test_brief_rotates_two_items_and_keeps_inbox_across_repeated_runs(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = make_copy(Path(temporary))
            fixture_dir = Path(temporary) / "feeds"
            fixture_dir.mkdir()
            dates = [
                "2025-01-01T00:00:00Z",
                "2025-01-02T00:00:00Z",
                "2025-01-03T00:00:00Z",
                "2025-01-04T00:00:00Z",
                "2025-01-05T00:00:00Z",
            ]
            general_items = [
                ("General {}".format(number), "https://example.test/general/{}".format(number), date)
                for number, date in enumerate(dates, start=1)
            ]
            (fixture_dir / "general.xml").write_text(rss(general_items), encoding="utf-8")
            (fixture_dir / "github-a.xml").write_text(
                atom_commits(
                    "example-a",
                    [("A commit 1", "a111111", dates[0]), ("A commit 2", "a222222", dates[1])],
                ),
                encoding="utf-8",
            )
            (fixture_dir / "github-b.xml").write_text(
                atom_commits(
                    "example-b",
                    [("B commit 1", "b111111", dates[0]), ("B commit 2", "b222222", dates[1])],
                ),
                encoding="utf-8",
            )

            inbox_path = project / ".cache/atlas/inbox.jsonl"
            brief_path = project / ".cache/atlas/brief.jsonl"

            first = run_brief(project, fixture_dir)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            first_inbox = read_jsonl(inbox_path)
            self.assertEqual(len(first_inbox), 9)
            first_brief = read_jsonl(brief_path)
            first_general = [row["title"] for row in first_brief if row["source"] == "general"]
            self.assertEqual(first_general, ["General 5", "General 4"])
            for source in ("github-a", "github-b"):
                with self.subTest(source=source):
                    github_rows = [row for row in first_brief if row["source"] == source]
                    self.assertEqual(len(github_rows), 1)

            # The feeds now expose only one old entry each. Previously collected
            # candidates must remain in the inbox and continue rotating in briefs.
            (fixture_dir / "general.xml").write_text(rss([general_items[0]]), encoding="utf-8")
            (fixture_dir / "github-a.xml").write_text(
                atom_commits("example-a", [("A commit 2", "a222222", dates[1])]), encoding="utf-8"
            )
            (fixture_dir / "github-b.xml").write_text(
                atom_commits("example-b", [("B commit 2", "b222222", dates[1])]), encoding="utf-8"
            )

            second = run_brief(project, fixture_dir)
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            second_brief = read_jsonl(brief_path)
            second_general = [row["title"] for row in second_brief if row["source"] == "general"]
            self.assertEqual(second_general, ["General 3", "General 2"])

            third = run_brief(project, fixture_dir)
            self.assertEqual(third.returncode, 0, third.stdout + third.stderr)
            third_brief = read_jsonl(brief_path)
            third_general = [row["title"] for row in third_brief if row["source"] == "general"]
            self.assertEqual(third_general, ["General 1"])

            final_inbox = read_jsonl(inbox_path)
            self.assertEqual(final_inbox, first_inbox)
            for source in ("github-a", "github-b"):
                with self.subTest(source=source):
                    self.assertEqual(
                        len([row for row in third_brief if row["source"] == source]),
                        1,
                    )


if __name__ == "__main__":
    unittest.main()
