#!/usr/bin/env python3
"""内容校验：页面登记、front matter、H1、必需块、题目格式、索引新鲜度、孤儿页面。"""
import json
import pathlib
import re
import sys

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, 'reconfigure'):
        _s.reconfigure(encoding='utf-8')

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
sys.path.insert(0, str(root / 'tools'))
import build_index  # noqa: E402
import build_quiz  # noqa: E402: 导入时会执行一次生成，这里只借它的解析逻辑不调用 main

nav = (root / 'assets' / 'nav.js').read_text(encoding='utf-8')
entries = re.findall(r"title: '([^']+)', path: '([^']+)'", nav)
paths = [p for _, p in entries]
valid = set(paths) | {'index'}
problems = []
LEVELS = {'衔接', '核心', '进阶'}
tot_defs = tot_math = tot_ex = tot_q = tot_d = 0

for title, p in entries:
    f = root / 'docs' / (p + '.md')
    if not f.exists():
        problems.append(f'MISSING {p}')
        continue
    s = f.read_text(encoding='utf-8').replace('\r\n', '\n')
    if not s.startswith('---\n'):
        problems.append(f'{p}: no front matter')
    meta, body = build_index.parse_front(s)
    if meta.get('level') not in LEVELS:
        problems.append(f'{p}: level 必须是 衔接 / 核心 / 进阶')
    if not meta.get('summary'):
        problems.append(f'{p}: 缺少 summary')
    body_nocode = re.sub(r'```[\s\S]*?```', '', body)
    h1 = re.findall(r'^# (.+)$', body_nocode, re.M)
    if len(h1) != 1:
        problems.append(f'{p}: {len(h1)} H1 headings')
    elif h1[0].strip() != title.strip():
        problems.append(f'{p}: H1 与 nav 标题不一致 ({h1[0].strip()!r} vs {title!r})')

    kinds = re.findall(r'^```(math|defs|example|quiz|svg)\s*$', body, re.M)
    if 'math' not in kinds:
        problems.append(f'{p}: 没有 math 公式块')
    if 'defs' not in kinds:
        problems.append(f'{p}: 没有 defs 概念块')
    if 'example' not in kinds:
        problems.append(f'{p}: 没有 example 例题块')
    if 'quiz' not in kinds:
        problems.append(f'{p}: 没有 quiz 练习块')
    tot_math += kinds.count('math')
    tot_ex += len(re.findall(r'^step\s*:', body, re.M))
    tot_defs += len([l for l in body.split('\n') if re.match(r'^(定义|定理|公式|性质|方法|注意)\s*\|', l)])
    tot_q += len([l for l in body.split('\n') if re.match(r'^(choice|blank|self)\s*\|', l)])
    tot_d += kinds.count('svg')

    for link in re.findall(r'\]\(#/([^)#\s]+)', body_nocode):
        if link not in valid:
            problems.append(f'{p}: broken link #/{link}')

if len(paths) != len(set(paths)):
    problems.append('nav.js 中存在重复 path')

registered = set(paths) | {'index'}
for f in (root / 'docs').rglob('*.md'):
    key = f.relative_to(root / 'docs').as_posix()[:-3]
    if key not in registered:
        problems.append(f'ORPHAN docs/{key}.md 未登记到 nav.js')

idx = root / 'assets' / 'search-index.json'
if idx.exists():
    if json.loads(idx.read_text(encoding='utf-8')) != build_index.build(root):
        problems.append('search-index.json 已过期：请运行 python tools/build_index.py')
else:
    problems.append('缺少 assets/search-index.json')

qidx = root / 'assets' / 'quiz-index.json'
if qidx.exists():
    if json.loads(qidx.read_text(encoding='utf-8')) != build_quiz.build(root)[0]:
        problems.append('quiz-index.json 已过期：请运行 python tools/build_quiz.py')
else:
    problems.append('缺少 assets/quiz-index.json')

print(f'pages {len(paths)} concepts {tot_defs} math {tot_math} diagrams {tot_d} steps {tot_ex} questions {tot_q}')
print('\n'.join(problems) if problems else 'NO PROBLEMS')
sys.exit(1 if problems else 0)
