#!/usr/bin/env python3
"""Discover public RSS/Atom links. No article downloads or publishing."""
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache" / "atlas"
INBOX = CACHE / "inbox.jsonl"
BRIEF = CACHE / "brief.jsonl"
STATE = CACHE / "state.json"
LIMIT = 16 * 1024 * 1024


def key(url):
    """Compare links without rewriting the address a reader will open."""
    u = urlsplit(url.strip())
    host = (u.hostname or "").removeprefix("www.")
    if not host or u.scheme not in ("http", "https"):
        return ""
    if u.port and (u.scheme, u.port) not in (("http", 80), ("https", 443)):
        host += f":{u.port}"
    path = u.path.rstrip("/")
    query = parse_qsl(u.query, keep_blank_values=True)
    video = ""
    if host == "youtu.be":
        video = path.lstrip("/").split("/")[0]
    elif host in {"youtube.com", "m.youtube.com", "music.youtube.com", "youtube-nocookie.com"}:
        if path == "/watch":
            video = dict(query).get("v", "")
        elif path.startswith(("/shorts/", "/live/", "/embed/", "/v/")):
            video = path.split("/")[2]
    if video and re.fullmatch(r"[\w-]+", video):
        return "youtube:" + video
    params = [(k, v) for k, v in query if not k.lower().startswith("utm_")
              and k.lower() not in {"fbclid", "gclid", "mc_cid", "mc_eid"}]
    return host + path + ("?" + urlencode(sorted(params)) if params else "")


def entries(xml, source):
    root = ET.fromstring(xml)
    items = root.findall("./{*}channel/{*}item") + root.findall("./{*}entry")
    found = {}
    for item in items:
        for link in item.findall("{*}link"):
            if link.get("rel", "alternate") != "alternate":
                continue
            href = (link.get("href") or link.text or "").strip()
            if href:
                break
        else:
            href = item.findtext("{*}guid", "").strip()
            if not href.startswith(("https://", "http://")):
                continue
        url = urljoin(source["url"], href)
        identity = key(url)
        if identity:
            date = (item.findtext("{*}published") or item.findtext("{*}pubDate")
                    or item.findtext("{*}updated") or "")
            title = " ".join(item.findtext("{*}title", "").split())
            found.setdefault(identity, dict(source=source["id"], title=title or url,
                                            url=url, date=date.strip()))
    if not found:
        raise ValueError("没有可识别的 RSS/Atom 条目，保留上次记录")
    return found


def fetch(source, previous, fixtures):
    if fixtures:
        with (fixtures / (source["id"] + ".xml")).open("rb") as stream:
            return stream.read(LIMIT + 1), {}
    headers = {"User-Agent": "AI-Change-Atlas/1.0 (RSS reader)"}
    if previous.get("url") == source["url"]:
        headers.update(previous.get("conditional", {}))
    try:
        with urlopen(Request(source["url"], headers=headers), timeout=20) as response:
            validators = {"If-None-Match": response.headers.get("ETag"),
                          "If-Modified-Since": response.headers.get("Last-Modified")}
            return response.read(LIMIT + 1), {k: v for k, v in validators.items() if v}
    except HTTPError as exc:
        if exc.code == 304 and previous.get("conditional"):
            return None, previous["conditional"]
        raise


def rows(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def save(path, contents):
    with NamedTemporaryFile("w", dir=CACHE, encoding="utf-8", delete=False) as tmp:
        tmp.write(contents)
    Path(tmp.name).replace(path)


def published(value):
    try:
        dt = datetime.fromisoformat(value.removesuffix("Z") + ("+00:00" if value.endswith("Z") else ""))
    except ValueError:
        try:
            dt = parsedate_to_datetime(value)
        except (ValueError, TypeError, OverflowError):
            return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def make_brief(pending, state, limit):
    groups = {}
    for identity, row in pending.items():
        groups.setdefault(row["source"], []).append(identity)

    result = []
    for sid, links in groups.items():
        prior = state.setdefault(sid, {})
        fallback = datetime.min.replace(tzinfo=timezone.utc)
        links.sort(key=lambda k: published(pending[k]["date"])
                   or published(pending[k].get("received", "")) or fallback, reverse=True)
        # A single current commit is enough to prompt review of the repository.
        candidates = []
        has_commit = False
        for identity in links:
            if re.match(r"^github\.com/[^/]+/[^/]+/commit/[^/]+", identity):
                if has_commit:
                    continue
                has_commit = True
            candidates.append(identity)
        shown = set(prior.get("briefed", [])).intersection(candidates)
        if len(shown) == len(candidates):
            shown.clear()
        page = [k for k in candidates if k not in shown][:limit]
        prior["briefed"] = sorted(shown.union(page))
        for k in page:
            result.append({field: pending[k][field] for field in ("source", "title", "url", "date")})
    return result


def main():
    feeds = json.loads((ROOT / "feeds.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(
        description="从 feeds.json 增量发现候选，保存在 .cache/atlas/inbox.jsonl。",
        epilog="审完可从收件箱移除。保留 state.json 可避免再次出现。部分来源失败返回 1。")
    parser.add_argument("--source", action="append", choices=[f["id"] for f in feeds],
                        help="仅检查指定来源，可重复传入")
    parser.add_argument("--fixture-dir", type=Path,
                        help="离线读取目录里的 <来源 ID>.xml，仍写本地缓存，建议在临时副本中使用")
    parser.add_argument("--brief", type=int, metavar="N",
                        help="另写 brief.jsonl，每来源每次轮看最新未展示的 N 条，GitHub 提交只取最新一条")
    args = parser.parse_args()
    if args.brief is not None and args.brief < 1:
        parser.error("--brief 需要正整数")
    indexed = set()
    for row in rows(ROOT / "index.jsonl"):
        indexed.add(key(row["original"]))
        for url in (row.get("also") or {}).values():
            indexed.add(key(url))

    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    pending = {}
    for row in rows(INBOX) if INBOX.exists() else []:
        identity = key(row["url"])
        if identity not in indexed:
            pending.setdefault(identity, row)
    seen = indexed.union(pending)
    for prior in state.values():
        seen.update(prior.get("seen", []))

    failed = 0
    for source in feeds:
        sid = source["id"]
        if args.source and sid not in args.source:
            continue
        prior = state.setdefault(sid, {})
        prior["checked"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        try:
            xml, validators = fetch(source, prior, args.fixture_dir)
            if xml is not None and len(xml) > LIMIT:
                raise ValueError("源文件超过 16 MiB")
            found = {} if xml is None else entries(xml, source)
        except (OSError, HTTPException, ValueError, LookupError, ET.ParseError) as exc:
            prior["error"] = str(exc)
            failed += 1
            print(f"{sid} 读取失败 {exc}", file=sys.stderr)
            continue
        new = {k: v for k, v in found.items() if k not in seen}
        for row in new.values():
            if not published(row["date"]):
                row["received"] = prior["checked"]
        pending.update(new)
        seen.update(found)
        prior.update(url=source["url"], success=prior["checked"], conditional=validators,
                     seen=sorted(set(prior.get("seen", [])).union(found)))
        prior.pop("error", None)
        print(f"{sid} 新增 {len(new)}")
    CACHE.mkdir(parents=True, exist_ok=True)
    # Save candidates first. A retry after interruption can safely deduplicate them.
    save(INBOX, "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in pending.values()))
    if args.brief:
        brief = make_brief(pending, state, args.brief)
        save(BRIEF, "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in brief))
        print(f"本次简报 {len(brief)}，路径 {BRIEF}")
    save(STATE, json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    print(f"待处理 {len(pending)}，失败来源 {failed}，收件箱 {INBOX}")
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
