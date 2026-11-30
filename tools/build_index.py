#!/usr/bin/env python3
"""生成搜索索引 assets/search-index.json，并统计每页公式/概念/例题/练习数量。"""
import json
import pathlib
import re
import sys

MAX_CHARS = 40000


def parse_front(md):
    m = re.match(r'^---\r?\n([\s\S]*?)\r?\n---\r?\n?', md)
    meta, body = {}, md
    if m:
        body = md[m.end():]
        for line in m.group(1).splitlines():
            kv = re.match(r'^(\w+):\s*(.*)$', line)
            if kv:
                meta[kv.group(1)] = kv.group(2).strip()
    return meta, body


def tags_of(meta):
    raw = meta.get('tags', '').strip()
    if raw.startswith('[') and raw.endswith(']'):
        raw = raw[1:-1]
    return ' '.join(t.strip() for t in raw.split(',') if t.strip()).lower()


def plain(md):
    md = re.sub(r'```\w*', ' ', md)
    md = re.sub(r'<[^>]+>', ' ', md)
    md = re.sub(r'\[!(\w+)\]', ' ', md)
    md = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', md)
    md = re.sub(r'[#>*`|_]+', ' ', md)
    md = re.sub(r'-{3,}', ' ', md)
    md = re.sub(r'\s+', ' ', md)
    return md.strip()


def counts(body):
    m = x = q = d = 0
    kind = None
    for line in body.split('\n'):
        opened = re.match(r'^```(math|defs|example|quiz|svg)\s*$', line)
        if opened:
            kind = opened.group(1)
            continue
        if re.match(r'^```\s*$', line):
            kind = None
            continue
        if not kind:
            continue
        if kind == 'defs' and line.strip():
            m += 1
        if kind == 'example' and re.match(r'^step\s*:', line):
            x += 1
        if kind == 'quiz' and line.strip():
            q += 1
        if kind == 'svg' and re.match(r'^<svg', line):
            d += 1
    return m, x, q, d


def build(root):
    root = pathlib.Path(root)
    nav = (root / 'assets' / 'nav.js').read_text(encoding='utf-8')
    paths = re.findall(r"path: '([^']+)'", nav)
    docs = {}
    for p in paths:
        f = root / 'docs' / (p + '.md')
        if not f.exists():
            continue
        text = f.read_text(encoding='utf-8').replace('\r\n', '\n')
        meta, body = parse_front(text)
        m, x, q, d = counts(body)
        docs[p] = {
            't': tags_of(meta),
            'x': plain(body)[:MAX_CHARS],
            'm': m, 'ex': x, 'q': q, 'd': d,
        }
    return {'v': 1, 'docs': docs}


if __name__ == '__main__':
    base = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
    data = build(base)
    out = base / 'assets' / 'search-index.json'
    out.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'{len(data["docs"])} pages -> {out.name} ({out.stat().st_size // 1024} KB)')
