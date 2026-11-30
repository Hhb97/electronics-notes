#!/usr/bin/env python3
"""把每篇笔记里的 ```quiz 块整理成 assets/quiz-index.json。

行格式（字段用 ' | ' 分隔，选项/等价答案用 ';;' 分隔）：
  choice | 题干 | A ;; B ;; C ;; D | B | 解析
  blank  | 题干 | 1 ;; 一 | 解析 | 提示（可选）
  self   | 题干 | 参考思路 | 解析（可选）
"""
import json
import pathlib
import re
import sys


def build(root):
    root = pathlib.Path(root)
    nav = (root / 'assets' / 'nav.js').read_text(encoding='utf-8')
    paths = re.findall(r"path: '([^']+)'", nav)
    pages, problems = {}, []

    for p in paths:
        f = root / 'docs' / (p + '.md')
        if not f.exists():
            continue
        text = f.read_text(encoding='utf-8').replace('\r\n', '\n')
        items = []
        kind = None
        for ln, line in enumerate(text.split('\n'), 1):
            if re.match(r'^```quiz\s*$', line):
                kind = 'quiz'
                continue
            if kind and re.match(r'^```\s*$', line):
                kind = None
                continue
            if not kind or not line.strip():
                continue
            parts = [x.strip() for x in line.split(' | ')]
            typ = parts[0].lower()
            if typ == 'choice':
                if len(parts) < 5:
                    problems.append(f'{p}.md:{ln} choice 字段不足')
                    continue
                opts = [x.strip() for x in parts[2].split(';;')]
                ans = parts[3].strip().upper()
                if ans not in [chr(65 + i) for i in range(len(opts))]:
                    problems.append(f'{p}.md:{ln} choice 答案字母无效: {ans}')
                    continue
                items.append({
                    'id': p + '-' + str(len(items) + 1),
                    'type': 'choice', 'q': parts[1],
                    'options': opts, 'answer': ord(ans) - 65, 'exp': parts[4],
                })
            elif typ == 'blank':
                if len(parts) < 4:
                    problems.append(f'{p}.md:{ln} blank 字段不足')
                    continue
                items.append({
                    'id': p + '-' + str(len(items) + 1),
                    'type': 'blank', 'q': parts[1],
                    'answers': [x.strip() for x in parts[2].split(';;')],
                    'exp': parts[3], 'hint': parts[4] if len(parts) > 4 else '',
                })
            elif typ == 'self':
                if len(parts) < 3:
                    problems.append(f'{p}.md:{ln} self 字段不足')
                    continue
                items.append({
                    'id': p + '-' + str(len(items) + 1),
                    'type': 'self', 'q': parts[1], 'ref': parts[2],
                    'exp': parts[3] if len(parts) > 3 else '',
                })
            else:
                problems.append(f'{p}.md:{ln} 未知题型: {typ}')
        if items:
            pages[p] = {'items': items}
    return {'v': 1, 'pages': pages}, problems


if __name__ == '__main__':
    base = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
    data, problems = build(base)
    out = base / 'assets' / 'quiz-index.json'
    out.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    n = sum(len(v['items']) for v in data['pages'].values())
    print(f'{len(data["pages"])} pages, {n} questions -> {out.name} ({out.stat().st_size // 1024} KB)')
    for x in problems:
        print('PROBLEM', x)
    sys.exit(1 if problems else 0)
