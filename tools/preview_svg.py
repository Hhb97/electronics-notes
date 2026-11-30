#!/usr/bin/env python3
"""Dev helper: render selected ```svg blocks into standalone preview pages."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / '.preview'

CSS = """
:root{--bg:#f7f8fc;--surface:#fff;--text:#161a2b;--muted:#77809a;--border:#e4e7f1;
--accent:#4f46e5;--accent-soft:#eef0ff;--teal:#0d9488;--teal-soft:#e7f8f5;
--font:Inter,-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;}
body{margin:0;padding:18px;background:#fff;font-family:var(--font);color:var(--text);}
figure{margin:0 0 18px;}
figcaption{font-size:13px;color:var(--muted);text-align:center;margin-top:6px;}
svg{width:100%;height:auto;display:block;}
"""


def main():
    OUT.mkdir(exist_ok=True)
    picks = sys.argv[1:] or []
    blocks = []
    for f in sorted((ROOT / 'docs').rglob('*.md')):
        t = f.read_text(encoding='utf-8')
        for m in re.finditer(r'```svg\s*\n([\s\S]*?)```', t):
            body = m.group(1).strip().splitlines()
            cap = body[0].replace('caption:', '').strip() if body and body[0].startswith('caption') else ''
            svg = '\n'.join(l for l in body if not l.startswith('caption'))
            key = '%s/%s' % (f.parent.name, f.stem)
            blocks.append((key, cap, svg))
    for i in range(0, len(blocks), 3):
        group = blocks[i:i + 3]
        name = '-'.join(b[0].split('/')[-1] for b in group)
        if picks and not any(p in name for p in picks):
            continue
        html = ['<!doctype html><meta charset="utf-8"><style>%s</style>' % CSS]
        for key, cap, svg in group:
            html.append('<figure>%s<figcaption>%s · %s</figcaption></figure>' % (svg, key, cap))
        (OUT / (name + '.html')).write_text('\n'.join(html), encoding='utf-8')
        print(name)


if __name__ == '__main__':
    main()
