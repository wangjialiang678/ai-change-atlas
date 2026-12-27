"""Build public reading maps from the source index. No network access."""
import json
import re
from collections import defaultdict
from pathlib import Path
from discover import key

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def write(path, data):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(data.strip() + "\n", encoding="utf-8")


def link(label, target):
    return f"[{label}]({target})"


def anchor(row):
    return f"s{row['id']:02d}"


def entry(row, prefix="atlas/"):
    return link(row["guide"], prefix + row["topic"] + ".md#" + anchor(row))


def load():
    topics = json.loads(read("tools/topics.json"))
    ids, urls, records = set(), set(), []
    for raw in read("index.jsonl").splitlines():
        if not raw.strip():
            continue
        row = json.loads(raw)
        if not all(row.get(f) for f in "id topic title by date guide desc original scope".split()):
            raise ValueError(f"缺少来源或导读字段 {row.get('id')}")
        if row["topic"] not in topics or type(row["id"]) is not int or row["id"] < 1:
            raise ValueError("未知主题或编号")
        if "local" in row or re.search(r"/Users/|/private/tmp/|file://|\.\./local/|\]\(local/", raw):
            raise ValueError("索引中有本机路径")
        for url in [row["original"], *row.get("also", {}).values(), row.get("channel", row["original"])]:
            if not key(url) or any(c.isspace() for c in url):
                raise ValueError(f"无效网址 {row['id']} {url}")
        uid = key(row["original"])
        if row["id"] in ids or uid in urls:
            raise ValueError(f"重复编号或原作 {row['id']}")
        ids.add(row["id"])
        urls.add(uid)
        records.append(row)
    return topics, sorted(records, key=lambda x: (x["date"], -x["id"]), reverse=True)


def main():
    topics, records = load()
    by_id = {r["id"]: r for r in records}
    related = defaultdict(list)
    for record in records:
        targets = record.get("related", [])
        if (not isinstance(targets, list) or any(type(i) is not int or i not in by_id
                or i == record["id"] for i in targets) or len(set(targets)) != len(targets)):
            raise ValueError(f"无效关联编号 {record['id']}")
        for i in targets:
            for left, right in ((record["id"], i), (i, record["id"])):
                if right not in related[left]:
                    related[left].append(right)
    grouped, people, shows = defaultdict(list), defaultdict(list), defaultdict(list)
    for r in records:
        grouped[r["topic"]].append(r)
        for name in dict.fromkeys(r.get("people") or [r["by"]]):
            people[name].append(r)
        if r.get("show"):
            shows[r["show"]].append(r)

    menu = "[首页](README.md) · [议题地图](atlas/README.md) · [人物与机构](sources.md) · [节目](podcasts.md) · [信息源](channels.md)"
    headings = {t: topics[t][0].splitlines()[0][2:] for t in topics if t in grouped}
    directory = "# 议题地图\n\n" + menu.replace("](", "](../")
    directory += f"\n\n{len(records)} 份材料，{len(grouped)} 个主题。每篇都有独立出处和阅读范围。\n"
    for t, heading in headings.items():
        group = grouped[t]
        directory += f"\n- [{heading}]({t}.md)（{len(group)}）　{entry(group[0], '')}\n"
        intro, footer = topics[t]
        blocks = [intro]
        for r in group:
            desc = r["desc"]
            source = link(r["title"], r["original"])
            block = f'<a id="{anchor(r)}"></a>\n\n### {r["guide"]}\n\n{desc}\n\n'
            block += f"{r['by']} · {r['date']} · {source} · {r['scope']}"
            if r.get("detail"):
                block += "\n\n" + r["detail"]
            seen = set(re.findall(r"\]\((https?://[^)]+)\)", block))
            extras = []
            for label, url in r.get("also", {}).items():
                if url not in seen:
                    extras.append(link(label, url))
                    seen.add(url)
            if extras:
                block += "\n\n" + " · ".join(extras)
            links = [entry(by_id[i], "") for i in related[r["id"]]
                     if ".md#" + anchor(by_id[i]) + ")" not in block]
            if links:
                block += "\n\n相关材料 · " + " · ".join(links)
            blocks.append(block)
        write(f"atlas/{t}.md", "\n\n".join(blocks + ["---", footer]))

    additions = sorted((r for r in records if r.get("added")),
                       key=lambda r: (r["added"], r["date"]), reverse=True)
    directory += '\n<a id="new"></a>\n\n## 最近收录\n\n按收录日分组，每条前面标原作发布日期。\n'
    last = None
    for r in additions:
        if r["added"] != last:
            last = r["added"]
            directory += f"\n### {last}\n\n"
        directory += f"- {r['date']}　{entry(r, '')} · {r['by']}\n"
    write("atlas/README.md", directory)

    names = sorted(people, key=lambda k: (-len(people[k]), k.casefold()))
    sources = '# 人物与机构\n\n' + menu + '\n\n<a id="people-list"></a>\n\n'
    sources += "按收录数量排序。人名下列出作品、共同署名和参与的对谈，主持与受访角色见各篇原始出处。\n\n"
    sources += "\n\n".join(f"**{n}**　" + " · ".join(map(entry, people[n])) for n in names)
    sources += "\n\n## 按原题查找\n"
    for r in records:
        sources += f'\n<a id="{anchor(r)}"></a>\n\n{r["date"]} · {link(r["title"], r["original"])} · {entry(r)}\n'
    write("sources.md", sources)

    count = sum(map(len, shows.values()))
    podcasts = f"# 播客、视频与演讲\n\n{menu}\n\n共 {count} 期，按各节目最近收录的原作日期排列。\n"
    podcasts += "\n## 节目目录\n\n" + " · ".join(
        link(f"{name}（{len(group)}）", f"#show-{min(r['id'] for r in group)}")
        for name, group in sorted(shows.items(), key=lambda pair: pair[0].casefold())) + "\n"
    for name, guests in shows.items():
        podcasts += f'\n<a id="show-{min(r["id"] for r in guests)}"></a>\n'
        channel = next((r["channel"] for r in guests if r.get("channel") and "watch?" not in r["channel"]), None)
        podcasts += f"\n## {link(name, channel) if channel else name}\n"
        for r in guests:
            podcasts += f"\n- {r['date']}　{entry(r)} · {link(r['title'], r['original'])}　{r['scope']}\n"
    write("podcasts.md", podcasts)

    home = "# AI Change Atlas · AI 时代的变化地图\n\n"
    home += "AI 进入课堂、公司和日常生活之后，哪些事情已经改变？从一次访谈、一篇文章或一项研究出发，读到当事人怎么做、遇到什么，又为什么改变想法。\n\n"
    home += menu.split(" · ", 1)[1] + " · [最近收录](atlas/README.md#new) · [机器可读索引](index.jsonl)\n\n"
    home += f"**{len(records)} 份材料　{len(headings)} 个主题　{count} 期节目与演讲**\n"
    if additions:
        home += f"\n最近收录于 {additions[0]['added']}。下方按原作发表日期排列，补录的旧访谈见[最近收录](atlas/README.md#new)。\n"
    home += "\n## 最近发表\n"
    for r in records[:10]:
        home += f"\n**{entry(r)}**　{r['by']} · {link(r['date'], r['original'])}\n\n{r['desc']}\n"
    home += "\n## 按主题浏览\n\n" + "　·　".join(link(v, "atlas/"+t+".md") for t, v in headings.items())
    home += "\n\n" + read("tools/reading.md.in").strip()
    home += "\n\n## 阅读与补充\n\n每条记录注明原作与阅读范围。公开版以原创导读、原文、字幕入口和时间定位为主。长篇精编按需在本机生成。\n\n[补充与纠错](CONTRIBUTING.md) · [精编提示词](READING.md) · [如何持续更新](UPDATE.md)\n"
    write("README.md", home)

    # Private reading links are computed only from files already on this machine.
    if (ROOT / "local").is_dir():
        files = {int(p.name.split("-")[0]): p.name for p in (ROOT / "local").glob("[0-9]*-*.md")}
        def local_link(r):
            return link(r["guide"], files[r["id"]]) if r["id"] in files else entry(r, "../atlas/")
        private = "# 本机阅读目录\n\n[议题地图](../atlas/README.md) · [按节目找](#shows) · [按姓名找](#people-list) · [首页](../README.md)\n\n"
        private += f"{len(records)} 份材料，其中 {len(files)} 份有本机精编。其余标题打开导读，日期回到原作。\n\n## 最近收录的精编\n\n"
        private += "\n".join("- " + local_link(r) for r in additions if r["id"] in files) + "\n\n"
        private += " · ".join(link(v, "#topic-"+t) for t,v in headings.items())
        for t, heading in headings.items():
            private += f'\n\n<a id="topic-{t}"></a>\n\n## {heading}\n'
            for r in grouped[t]:
                kind = "精编" if r["id"] in files else "索引"
                private += f"\n- {kind} · {local_link(r)}　{r['by']} · {link(r['date'],r['original'])} · {r['scope']}\n"
        private += '\n<a id="shows"></a>\n\n## 按节目找\n\n'
        private += "\n\n".join("**"+name+"**　"+" · ".join(map(local_link,rs)) for name,rs in shows.items())
        private += '\n\n<a id="people"></a>\n<a id="people-list"></a>\n\n## 按姓名找\n\n'
        private += "\n\n".join("**"+n+"**　"+" · ".join(map(local_link,people[n])) for n in names)
        write("local/README.md", private)
    print(f"{len(records)} sources, {len(headings)} topics, {count} episodes")


if __name__ == "__main__":
    main()
