"""Record an Atlas run and close only candidates reviewed locally."""
import argparse
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

from discover import ROOT, INBOX, BRIEF, STATE, key, rows

LOCAL = ROOT / 'local'
LOG = LOCAL / 'runs'
STATUS = LOCAL / 'STATUS.md'


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile('w', dir=path.parent, delete=False, encoding='utf-8') as f:
        f.write(value)
    Path(f.name).replace(path)


def load(path):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}


def read_lines(path):
    return rows(path) if path.exists() else []


def status(run, message, ok=False):
    day = run['day']
    run.update(message=message, ok=ok, updated=datetime.now().astimezone().isoformat(timespec='seconds'))
    write(LOG / (day + '.json'), json.dumps(run, ensure_ascii=False, indent=2) + '\n')
    write(STATUS, f"# Atlas 每日汇编 · {day}\n\n**{message}**\n\n记录时间 {run['updated']}\n\n"
          f"[每日记录](runs/{day}.json) · [筛选记录目录](reviewed/) · [本机阅读](README.md)\n\n"
          "按本机日期查看。当天未运行时这里保留上次日期。运行中长时间未变，说明尚未确认完成。\n")
    print(day, message)
    return 0 if ok else 1


def main(action):
    day = date.today().isoformat()
    run = load(LOG / (day + '.json'))
    if action == 'check':
        if not run:
            print(day, '今天尚无执行记录')
            return 1
        print(day, run['message'], run['updated'])
        return int(not run['ok'])
    if action == 'begin':
        started = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        run = dict(day=day, started=started, previous=len(read_lines(INBOX)),
                   size=len(rows(ROOT / 'index.jsonl')), notes=len(list(LOCAL.glob('[0-9]*-*.md'))))
        status(run, '运行中，等待采集、筛选与验证完成')
        return 0
    if not run:
        print(day, '缺少当日开始记录，保留收件箱')
        return 1
    if run['ok']:
        print(day, run['message'])
        return 0
    if action == 'fail':
        return status(run, '异常，构建、测试或写入未完成，请检查本次任务记录')
    state = load(STATE)
    feeds = load(ROOT / 'feeds.json')
    if not feeds:
        return status(run, '异常，订阅清单为空')
    failed = {}
    for feed in feeds:
        sid = feed['id']
        s = state.get(sid, {})
        if s.get('error') or s.get('checked','') < run['started'] or s.get('success') != s.get('checked'):
            failed[sid] = s.get('error') or '本轮未成功读取'
    inbox = read_lines(INBOX)
    index = rows(ROOT / 'index.jsonl')
    ids = {r['id'] for r in index}
    reviewed = {}
    for r in read_lines(LOCAL / 'reviewed' / (day + '-daily.jsonl')):
        if r.get('why','').strip() and r.get('status') in {'keep','skip','dup','signal'}:
            if r['status'] in {'keep','dup'} and (not r.get('ids') or not set(r['ids']) <= ids):
                continue
            reviewed[key(r['url'])] = r
    done = {key(r['url']) for r in inbox if key(r['url']) in reviewed
            and key(r['url']) in state.get(r['source'],{}).get('seen',[])}
    remaining = len(inbox) - len(done)
    total = len(feeds)
    run.update(failed=failed, sources=total, reviewed=len(done), pending=remaining,
               added=len(index)-run['size'], abridged=len(list(LOCAL.glob('[0-9]*-*.md')))-run['notes'])
    message = (f"来源 {total-len(failed)}/{total}，筛选 {len(done)}，新增索引 {run['added']}，"
               f"精编 {run['abridged']}，待处理 {remaining}")
    if failed or remaining or run['added'] < 0 or run['abridged'] < 0:
        why = '。失败或未查来源 ' + '、'.join(failed) if failed else ''
        return status(run, '异常，' + message + why + '。本轮收件箱保留')
    for path in (BRIEF, INBOX):
        left = [r for r in read_lines(path) if key(r['url']) not in done]
        write(path, ''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in left))
    return status(run, '完成，' + message, True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['begin','finish','fail','check'])
    sys.exit(main(parser.parse_args().action))
