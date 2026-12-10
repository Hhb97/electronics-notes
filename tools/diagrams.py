#!/usr/bin/env python3
"""Regenerate every inline schematic in docs/**/*.md from a small symbol library.

Why this exists: the first pass drew each circuit by hand-placing paths, so
symbols did not look like symbols, wires ran through components and labels
collided with lines. Here every part is a function with fixed geometry, and all
drawings share one grid (10 px), one stroke weight (1.7) and one type scale.

Run `python tools/diagrams.py` to rewrite the ```svg blocks in place.
"""
import math
import pathlib
import re

CUR = 'currentColor'
ACC = 'var(--accent)'
TEA = 'var(--teal)'
MUT = 'var(--muted)'
SOFT_A = 'var(--accent-soft)'
SOFT_T = 'var(--teal-soft)'
SURF = 'var(--surface)'

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'


def n(v):
    s = '%.1f' % v
    return s[:-2] if s.endswith('.0') else s


# ---------------------------------------------------------------- primitives

def wire(pts, color=CUR, w=None, dash=None):
    d = 'M' + ' L'.join('%s %s' % (n(x), n(y)) for x, y in pts)
    a = ' stroke="%s"' % color
    if w:
        a += ' stroke-width="%s"' % n(w)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    return '<path d="%s"%s/>' % (d, a)


def line(x1, y1, x2, y2, color=CUR, w=None, dash=None):
    return wire([(x1, y1), (x2, y2)], color, w, dash)


def dot(x, y, color=CUR, r=3.4):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="none"/>' % (n(x), n(y), n(r), color)


def text(x, y, s, size=13, color=CUR, anchor='start', weight=None):
    a = ' x="%s" y="%s" font-size="%s" fill="%s" stroke="none"' % (n(x), n(y), n(size), color)
    if anchor != 'start':
        a += ' text-anchor="%s"' % anchor
    if weight:
        a += ' font-weight="%s"' % weight
    return '<text%s>%s</text>' % (a, s)


def rect(x, y, w, h, color=CUR, rx=6, fill=SURF, dash=None, sw=None):
    a = ' x="%s" y="%s" width="%s" height="%s"' % (n(x), n(y), n(w), n(h))
    if rx:
        a += ' rx="%s"' % n(rx)
    a += ' stroke="%s" fill="%s"' % (color, fill)
    if dash:
        a += ' stroke-dasharray="%s"' % dash
    if sw:
        a += ' stroke-width="%s"' % n(sw)
    return '<rect%s/>' % a


def head(x, y, angle, color=CUR, size=7):
    """Solid arrow head at (x, y) pointing along `angle` (degrees)."""
    a = math.radians(angle)
    p = [(0, 0), (-size, size * 0.55), (-size, -size * 0.55)]
    pts = []
    for dx, dy in p:
        pts.append((x + dx * math.cos(a) - dy * math.sin(a),
                    y + dx * math.sin(a) + dy * math.cos(a)))
    d = 'M' + ' L'.join('%s %s' % (n(px), n(py)) for px, py in pts) + ' Z'
    return '<path d="%s" fill="%s" stroke="none"/>' % (d, color)


def arrow(x1, y1, x2, y2, color=CUR, w=None, dash=None, size=7):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return [wire([(x1, y1), (x2, y2)], color, w, dash), head(x2, y2, ang, color, size)]


# ------------------------------------------------------------------- symbols

def res_h(cx, cy, w=40, h=16, color=CUR):
    return rect(cx - w / 2, cy - h / 2, w, h, color, rx=0)


def res_v(cx, cy, h=40, w=16, color=CUR):
    return rect(cx - w / 2, cy - h / 2, w, h, color, rx=0)


def cap_h(cx, cy, plate=24, gap=9, color=CUR):
    return [line(cx - gap / 2, cy - plate / 2, cx - gap / 2, cy + plate / 2, color, 2.2),
            line(cx + gap / 2, cy - plate / 2, cx + gap / 2, cy + plate / 2, color, 2.2)]


def cap_v(cx, cy, plate=24, gap=9, color=CUR):
    return [line(cx - plate / 2, cy - gap / 2, cx + plate / 2, cy - gap / 2, color, 2.2),
            line(cx - plate / 2, cy + gap / 2, cx + plate / 2, cy + gap / 2, color, 2.2)]


def gnd(x, y, color=MUT):
    return [line(x, y, x, y + 9, color),
            line(x - 13, y + 9, x + 13, y + 9, color),
            line(x - 8, y + 15, x + 8, y + 15, color),
            line(x - 3, y + 21, x + 3, y + 21, color)]


def opamp(x, y, w=92, h=92, color=ACC):
    """Triangle with left edge at x. Returns (elements, ports dict)."""
    els = ['<path d="M%s %s L%s %s L%s %s Z" stroke="%s" fill="%s"/>'
           % (n(x), n(y - h / 2), n(x), n(y + h / 2), n(x + w), n(y), color, SOFT_A)]
    m = y - h / 4
    p = y + h / 4
    els.append(text(x + 12, m + 5, '−', 15, color))
    els.append(text(x + 12, p + 5, '+', 15, color))
    return els, {'minus': (x, m), 'plus': (x, p), 'out': (x + w, y)}


def npn(x, y, s=1.0, color=ACC, circle=True, sw=1.7):
    els = []
    if circle:
        els.append('<circle cx="%s" cy="%s" r="%s" stroke="%s" fill="none"/>'
                   % (n(x + 6 * s), n(y), n(32 * s), color))
    els.append(line(x - 26 * s, y, x, y, color))                      # base lead
    els.append(line(x, y - 18 * s, x, y + 18 * s, color, 3.6 * s))     # base bar
    els.append(line(x, y - 9 * s, x + 21 * s, y - 31 * s, color))      # collector
    els.append(line(x, y + 9 * s, x + 21 * s, y + 31 * s, color))      # emitter
    els += arrow(x + 21 * s, y + 31 * s, x + 21 * s, y + 31 * s, color, size=0)
    ang = math.degrees(math.atan2(31 * s, 21 * s))
    els.append(head(x + 21 * s - 9 * s * math.cos(math.radians(ang)),
                    y + 31 * s - 9 * s * math.sin(math.radians(ang)), ang, color, 8 * s))
    return els, {'b': (x - 26 * s, y), 'c': (x + 21 * s, y - 31 * s), 'e': (x + 21 * s, y + 31 * s)}


def pnp(x, y, s=1.0, color=TEA, circle=True):
    els = []
    if circle:
        els.append('<circle cx="%s" cy="%s" r="%s" stroke="%s" fill="none"/>'
                   % (n(x + 6 * s), n(y), n(32 * s), color))
    els.append(line(x - 26 * s, y, x, y, color))
    els.append(line(x, y - 18 * s, x, y + 18 * s, color, 3.6 * s))
    els.append(line(x, y - 9 * s, x + 21 * s, y - 31 * s, color))
    els.append(line(x, y + 9 * s, x + 21 * s, y + 31 * s, color))
    ang = math.degrees(math.atan2(31 * s, 21 * s))
    els.append(head(x + 4 * s, y + 15 * s, ang, color, 8 * s))  # arrow points into base
    return els, {'b': (x - 26 * s, y), 'c': (x + 21 * s, y - 31 * s), 'e': (x + 21 * s, y + 31 * s)}


def nmos(x, y, color=TEA):
    """N-channel enhancement MOSFET, gate on the left."""
    els = [line(x - 46, y, x - 16, y, color),                 # gate lead
           line(x - 16, y - 32, x - 16, y + 32, color, 2.6)]  # gate plate
    for a, b in ((-32, -12), (-6, 6), (12, 32)):
        els.append(line(x, y + a, x, y + b, color, 3.0))      # channel segments
    els += [line(x, y - 22, x + 30, y - 22, color),
            line(x + 30, y - 22, x + 30, y - 54, color),      # drain
            line(x, y + 22, x + 30, y + 22, color),
            line(x + 30, y + 22, x + 30, y + 54, color),      # source
            line(x, y, x + 30, y, color),
            line(x + 30, y, x + 30, y + 22, color),           # body tied to source
            head(x + 3, y, 180, color, 7)]
    return els, {'g': (x - 46, y), 'd': (x + 30, y - 54), 's': (x + 30, y + 54)}


def diode(x, y, angle=0, size=22, color=CUR):
    h = size / 2
    body = ('<path d="M%s %s L%s %s L%s %s Z" stroke="%s" fill="%s"/>'
            % (n(x - h), n(y - h), n(x - h), n(y + h), n(x + h), n(y), color, SURF))
    bar = line(x + h, y - h, x + h, y + h, color)
    return '<g transform="rotate(%s %s %s)">%s%s</g>' % (n(angle), n(x), n(y), body, bar)


def block(x, y, w, h, label, color=ACC, sub=None, size=13):
    els = [rect(x, y, w, h, color, rx=8)]
    if sub:
        els.append(text(x + w / 2, y + h / 2 - 2, label, size, color, 'middle'))
        els.append(text(x + w / 2, y + h / 2 + 17, sub, 11.5, MUT, 'middle'))
    else:
        els.append(text(x + w / 2, y + h / 2 + 4.5, label, size, color, 'middle'))
    return els


def ff(x, y, w=74, h=78, label='FF0', color=ACC):
    """Edge-triggered flip-flop box: clock triangle on the left edge."""
    els = [rect(x, y, w, h, color, rx=4),
           line(x, y + h * 0.62, x + 12, y + h * 0.72, color),
           line(x + 12, y + h * 0.72, x, y + h * 0.82, color),
           text(x + w / 2 + 4, y + h / 2 + 5, label, 12.5, color, 'middle')]
    return els, {'clk': (x, y + h * 0.72), 'in': (x, y + 20), 'q': (x + w, y + 20),
                 'qn': (x + w, y + h - 20)}


def and_gate(x, y, h=64, color=ACC):
    r = h / 2
    d = 'M%s %s H%s A%s %s 0 0 1 %s %s H%s Z' % (
        n(x), n(y - r), n(x + 22), n(r), n(r), n(x + 22), n(y + r), n(x))
    return ['<path d="%s" stroke="%s" fill="%s"/>' % (d, color, SURF)]


def or_gate(x, y, h=64, color=TEA, w=58):
    r = h / 2
    d = ('M%s %s C%s %s %s %s %s %s C%s %s %s %s %s %s '
         'C%s %s %s %s %s %s Z'
         % (n(x), n(y - r), n(x + w * 0.45), n(y - r * 0.85), n(x + w * 0.80), n(y - r * 0.45), n(x + w), n(y),
            n(x + w * 0.80), n(y + r * 0.45), n(x + w * 0.45), n(y + r * 0.85), n(x), n(y + r),
            n(x + w * 0.30), n(y + r * 0.38), n(x + w * 0.30), n(y - r * 0.38), n(x), n(y - r)))
    return ['<path d="%s" stroke="%s" fill="%s"/>' % (d, color, SURF)]


def not_gate(x, y, h=64, color=CUR):
    r = h / 2
    els = ['<path d="M%s %s L%s %s L%s %s Z" stroke="%s" fill="%s"/>'
           % (n(x), n(y - r), n(x), n(y + r), n(x + 40), n(y), color, SURF),
           '<circle cx="%s" cy="%s" r="7" stroke="%s" fill="%s"/>' % (n(x + 47), n(y), color, SURF)]
    return els


_ARGC = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'A': 7, 'Z': 0}


def _path_points(d):
    """Points touched by a path, command aware (no arc bulges, good enough)."""
    toks = re.findall(r'[A-Za-z]|-?\d+\.?\d*', d)
    pts, i, cmd = [], 0, None
    cur = (0.0, 0.0)
    while i < len(toks):
        t = toks[i]
        if t.isalpha():
            cmd = t.upper()
            i += 1
            if cmd == 'Z':
                continue
            continue
        need = _ARGC.get(cmd, 2)
        args = [float(v) for v in toks[i:i + need]]
        i += need
        if cmd in ('M', 'L', 'T'):
            cur = (args[-2], args[-1])
        elif cmd == 'H':
            cur = (args[0], cur[1])
        elif cmd == 'V':
            cur = (cur[0], args[0])
        elif cmd in ('C', 'S', 'Q'):
            for k in range(0, len(args) - 1, 2):
                pts.append((args[k], args[k + 1]))
            cur = (args[-2], args[-1])
        elif cmd == 'A':
            cur = (args[-2], args[-1])
        pts.append(cur)
        if cmd == 'M':
            cmd = 'L'
    return pts


def _bbox(els):
    """Tight bounding box so the drawing fills the text column."""
    import xml.etree.ElementTree as ET
    root = ET.fromstring('<g>%s</g>' % ''.join(els))
    box = [1e9, 1e9, -1e9, -1e9]

    def grow(x1, y1, x2, y2):
        box[0] = min(box[0], x1); box[1] = min(box[1], y1)
        box[2] = max(box[2], x2); box[3] = max(box[3], y2)

    def walk(node, dx=0.0, dy=0.0):
        tag = node.tag.split('}')[-1]
        g = node.attrib
        if tag == 'path':
            for x, y in _path_points(g.get('d', '')):
                grow(x + dx, y + dy, x + dx, y + dy)
            w = float(g.get('stroke-width', 1.7)) / 2
            box[0] -= w; box[1] -= w; box[2] += w; box[3] += w
        elif tag == 'circle':
            cx, cy = float(g['cx']) + dx, float(g['cy']) + dy
            r = float(g.get('r', 0))
            grow(cx - r, cy - r, cx + r, cy + r)
        elif tag == 'rect':
            x, y = float(g['x']) + dx, float(g['y']) + dy
            grow(x, y, x + float(g['width']), y + float(g['height']))
        elif tag == 'text':
            size = float(g.get('font-size', 13))
            s = ''.join(node.itertext())
            wid = sum(size * (1.0 if ord(c) > 0x2000 else 0.56) for c in s)
            x, y = float(g['x']) + dx, float(g['y']) + dy
            anchor = g.get('text-anchor', 'start')
            if anchor == 'middle':
                x -= wid / 2
            elif anchor == 'end':
                x -= wid
            grow(x, y - size * 0.85, x + wid, y + size * 0.25)
        for child in node:
            walk(child, dx, dy)

    walk(root)
    return box


def wrap(w, h, els, pad=10, target=560):
    """Crop to content, then pad sideways to a common width so that the type
    scale is the same on every page."""
    flat = []

    def push(item):
        if isinstance(item, (list, tuple)):
            for sub in item:
                push(sub)
        else:
            flat.append(item)

    push(els)
    els = flat
    x1, y1, x2, y2 = _bbox(els)
    cw, ch = x2 - x1, y2 - y1
    W = max(cw + pad * 2, target)
    H = ch + pad * 2
    x1 -= (W - cw) / 2
    y1 -= pad
    body = '\n'.join(els)
    return ('<svg viewBox="%s %s %s %s" width="%s" height="%s" fill="none" stroke="currentColor" '
            'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" role="img">\n%s\n</svg>'
            % (n(x1), n(y1), n(W), n(H), n(W), n(H), body))


# ------------------------------------------------------------------ drawings

def d_amp_small():
    e = []
    e.append(wire([(70, 80), (210, 80)]))
    e += [dot(210, 80), line(210, 80, 210, 100), text(58, 86, 'b', 13, CUR, 'end'),
          text(196, 214, 'e', 13, CUR, 'middle')]
    e.append(res_v(210, 128, h=56, color=ACC))
    e += [text(236, 134, 'rbe', 12, ACC), line(210, 156, 210, 190)]
    e.append(wire([(160, 190), (470, 190)], MUT))
    e += gnd(470, 190)
    e.append(wire([(400, 110), (560, 110)], TEA))
    e += [dot(400, 110), text(566, 116, 'c', 13, TEA), line(400, 110, 400, 134, TEA)]
    e.append('<circle cx="400" cy="160" r="26" stroke="%s" fill="%s"/>' % (TEA, SURF))
    e += [line(400, 186, 400, 190, TEA)]
    e += arrow(400, 178, 400, 143, TEA, size=7)
    e += [text(434, 146, 'βib', 12.5, TEA)]
    e.append(text(70, 240, '输入端一个电阻，输出端一个受 i_b 控制的电流源', 12, MUT))
    return wrap(640, 260, e)


def d_bjt_bias():
    e = []
    e.append(wire([(120, 40), (430, 40)], MUT))
    e += [text(124, 31, '+Vcc', 12, MUT)]
    e.append(line(180, 40, 180, 88, ACC))
    e.append(res_v(180, 110, h=44, color=ACC))
    e += [text(192, 116, 'Rb1', 12, ACC), line(180, 132, 180, 160, ACC), dot(180, 160)]
    e.append(res_v(180, 218, h=44, color=ACC))
    e += [text(192, 224, 'Rb2', 12, ACC), line(180, 240, 180, 250, ACC)] + gnd(180, 250)
    e.append(wire([(180, 160), (255, 160)], ACC))
    tr, p = npn(281, 160, 1.0, ACC)
    e += tr
    e.append(text(244, 146, 'VT1', 12, ACC, 'end'))
    e.append(line(p['c'][0], p['c'][1], p['c'][0], 132, TEA))
    e.append(res_v(302, 110, h=44, color=TEA))
    e += [text(316, 116, 'Rc', 12, TEA), line(302, 88, 302, 40, TEA), dot(302, 40)]
    e += [dot(302, 132), wire([(302, 132), (420, 132)], TEA)]
    e += cap_h(441, 132, color=TEA)
    e += [text(441, 108, 'C2', 11.5, TEA, 'middle'), line(450, 132, 560, 132, TEA),
          text(566, 137, 'vo', 12, TEA)]
    e.append(line(p['e'][0], p['e'][1], p['e'][0], 206, TEA))
    e.append(res_v(302, 228, h=44, color=TEA))
    e += [text(316, 234, 'Re', 12, TEA), line(302, 250, 302, 258, TEA)] + gnd(302, 258)
    e.append(text(120, 300, 'Rb1、Rb2 固定基极电位，Re 稳住工作点', 12, MUT))
    return wrap(640, 320, e)


def d_bjt():
    e = []
    tr, p = npn(300, 150, 1.55, ACC)
    e += tr
    e.append(wire([(150, 150), (260, 150)]))
    e += arrow(150, 136, 236, 136, ACC, size=7)
    e += [text(196, 126, 'IB', 12, ACC, 'middle'), text(140, 138, 'B 基极', 13, CUR, 'end')]
    e += [line(p['c'][0], p['c'][1], p['c'][0], 70, TEA), line(p['c'][0], 70, 470, 70, TEA)]
    e += arrow(p['c'][0], 104, p['c'][0], 76, TEA, size=7)
    e += [text(p['c'][0] + 18, 92, 'IC', 12, TEA), text(476, 75, 'C 集电极', 13, TEA)]
    e += [line(p['e'][0], p['e'][1], p['e'][0], 230, TEA), line(p['e'][0], 230, 470, 230, TEA)]
    e += arrow(p['e'][0], 196, p['e'][0], 224, TEA, size=7)
    e += [text(p['e'][0] + 18, 216, 'IE', 12, TEA), text(476, 235, 'E 发射极', 13, TEA)]
    e.append(text(300, 278, 'IE = IB + IC，箭头朝外表示 NPN', 12, MUT, 'middle'))
    return wrap(640, 300, e)


def d_signal_chain():
    e = []
    xs = [(40, '传感器'), (190, '放大器'), (340, '滤波器'), (490, '输出')]
    for i, (x, lab) in enumerate(xs):
        e += block(x, 80, 120, 64, lab, ACC if i in (1, 2) else TEA)
        if i:
            e += arrow(x - 30, 112, x - 4, 112, CUR, size=7)
    notes = ['弱信号 mV 级', '提高幅度', '抑制噪声', '送 ADC 采样']
    for (x, _), note in zip(xs, notes):
        e.append(wire([(x + 60, 144), (x + 60, 162)], MUT, dash='3 4'))
        e.append(text(x + 60, 178, note, 11.5, MUT, 'middle'))
    e.append(text(40, 46, '模拟信号链：每一级只负责一件事', 12.5, MUT))
    return wrap(640, 210, e)


def d_diode_circuit():
    e = []
    e.append(text(150, 46, '半波整流', 12.5, ACC, 'middle'))
    e += ['<circle cx="78" cy="150" r="23" stroke="%s" fill="%s"/>' % (TEA, SURF),
          text(78, 157, '~', 17, TEA, 'middle')]
    e.append(wire([(78, 127), (78, 95), (137, 95)], TEA))
    e.append(diode(160, 95, 0, 22, ACC))
    e.append(wire([(183, 95), (268, 95), (268, 116)], TEA))
    e.append(res_v(268, 147, h=54, color=TEA))
    e += [text(284, 156, 'R 负载', 12, TEA)]
    e.append(wire([(268, 174), (268, 215), (78, 215), (78, 173)], TEA))
    e += [text(160, 82, 'D', 12, ACC, 'middle'), text(48, 156, 'ui', 12, MUT, 'end')]

    e.append(text(480, 46, '桥式整流', 12.5, TEA, 'middle'))
    L, T, R, B = (395, 152), (475, 92), (555, 152), (475, 212)
    for a, b in ((L, T), (T, R), (B, L), (B, R)):
        ux, uy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(ux, uy)
        ux, uy = ux / ln, uy / ln
        e.append(line(a[0] + ux * 3, a[1] + uy * 3, a[0] + ux * (ln / 2 - 11), a[1] + uy * (ln / 2 - 11), TEA))
        e.append(line(a[0] + ux * (ln / 2 + 11), a[1] + uy * (ln / 2 + 11), b[0] - ux * 3, b[1] - uy * 3, TEA))
    e.append(diode(435, 122, -36.87, 22, TEA))
    e.append(diode(515, 122, -143.13, 22, TEA))
    e.append(diode(435, 182, -143.13, 22, TEA))
    e.append(diode(515, 182, -36.87, 22, TEA))
    e += [text(416, 138, 'D1', 11, MUT, 'end'), text(536, 138, 'D2', 11, MUT),
          text(416, 200, 'D3', 11, MUT, 'end'), text(536, 200, 'D4', 11, MUT)]
    e += [dot(*L, TEA), dot(*T, TEA), dot(*R, TEA), dot(*B, TEA)]
    e.append(wire([(T[0], T[1]), (T[0], 66), (620, 66), (620, 118)], TEA))
    e.append(wire([(B[0], B[1]), (B[0], 238), (620, 238), (620, 182)], TEA))
    e.append(res_v(620, 150, h=64, color=TEA))
    e += [text(592, 60, '+', 14, ACC), text(592, 246, '−', 14, ACC)]
    e += ['<circle cx="%s" cy="152" r="15" stroke="%s" fill="%s"/>' % (n(L[0] - 42), TEA, SURF),
          text(L[0] - 42, 158, '~', 14, TEA, 'middle'),
          line(L[0] - 27, 152, L[0] - 6, 152, TEA),
          text(L[0] - 42, 186, 'AC 输入', 11, MUT, 'middle')]
    e += [line(R[0] + 6, 152, R[0] + 26, 152, TEA),
          '<circle cx="%s" cy="152" r="3.4" stroke="%s" fill="%s"/>' % (n(R[0] + 29), TEA, SURF)]
    e += [text(620, 110, 'RL', 11, MUT, 'middle')]
    e.append(text(480, 286, '正半周 D1、D4 导通，负半周 D2、D3 导通', 12, MUT, 'middle'))
    return wrap(640, 300, e)


def d_feedback():
    e = []
    e.append('<circle cx="96" cy="110" r="19" stroke="%s" fill="%s"/>' % (CUR, SURF))
    e += [text(84, 105, '+', 13, CUR, 'middle'), text(106, 125, '−', 13, CUR, 'middle')]
    e += arrow(24, 110, 74, 110, CUR, size=7) + [text(24, 100, 'xi', 12, MUT)]
    e += block(152, 80, 140, 60, '基本放大 A', ACC)
    e += arrow(115, 110, 148, 110, CUR, size=7)
    e += [text(146, 74, 'xi′', 11.5, MUT)]
    e.append(wire([(292, 110), (470, 110)], TEA))
    e += [dot(470, 110), text(482, 104, 'xo', 12, TEA)]
    e += block(330, 168, 124, 52, '反馈网络 F', TEA)
    e.append(wire([(470, 110), (470, 194), (458, 194)], TEA))
    e.append(wire([(330, 194), (96, 194), (96, 129)], TEA))
    e += arrow(96, 150, 96, 131, TEA, size=7)
    e += [text(246, 216, 'xf  反馈信号', 11.5, TEA, 'middle')]
    return wrap(640, 240, e)


def d_fet():
    e = []
    els, p = nmos(300, 150, TEA)
    e += els
    e += [text(250, 156, 'G 栅极', 13, CUR, 'end'), text(342, 104, 'D 漏极', 13, TEA),
          text(342, 208, 'S 源极', 13, TEA)]
    e.append(text(250, 106, '绝缘层', 11, MUT, 'end'))
    e.append(text(320, 258, '栅极加正压，感应出 N 沟道后导通', 12, MUT, 'middle'))
    return wrap(640, 280, e)


def d_filter():
    e = []
    e += arrow(24, 120, 56, 120, CUR, size=7) + [text(24, 110, 'vi', 12, MUT)]
    e.append(res_h(80, 120, 40, 16, ACC))
    e += [text(80, 106, 'R', 12, ACC, 'middle'), line(100, 120, 130, 120, ACC), dot(130, 120)]
    e.append(line(130, 120, 130, 148, TEA))
    e += cap_v(130, 156, color=TEA) + [text(146, 162, 'C', 12, TEA)]
    e.append(line(130, 165, 130, 186, TEA)) 
    e += gnd(130, 186)
    els, p = opamp(200, 110, 92, 96, ACC)
    e += els
    e.append(wire([(130, 120), (170, 120), (170, p['plus'][1]), (200, p['plus'][1])], TEA))
    e += [line(p['minus'][0], p['minus'][1], 170, p['minus'][1], ACC)]
    e.append(wire([(p['out'][0], 110), (p['out'][0] + 10, 110)], ACC))
    e += [dot(p['out'][0] + 10, 110), line(p['out'][0] + 10, 110, p['out'][0] + 10, 44, ACC),
          line(p['out'][0] + 10, 44, 170, 44, ACC), line(170, 44, 170, p['minus'][1], ACC)]
    e.append(wire([(p['out'][0] + 10, 110), (470, 110)], TEA))
    e += [text(476, 104, 'vo', 12, TEA)]
    e.append(text(300, 232, 'R、C 决定截止频率，运放隔离负载', 12, MUT, 'middle'))
    return wrap(640, 260, e)


def d_opamp_circuit():
    e = []
    e += arrow(20, 110, 52, 110, CUR, size=7) + [text(20, 100, 'vi', 12, MUT)]
    e.append(res_h(80, 110, 40, 16, MUT))
    e += [text(80, 96, 'R1', 12, MUT, 'middle'), line(100, 110, 136, 110, MUT), dot(136, 110)]
    e.append(wire([(136, 110), (168, 110), (168, 86), (200, 86)], MUT))
    e += [text(124, 100, 'A', 12, MUT, 'end')]
    els, p = opamp(200, 110, 92, 96, ACC)
    e += els
    e.append(wire([(168, 134), (168, 160)], MUT))
    e += gnd(168, 158)
    e.append(wire([(136, 110), (136, 62), (196, 62)], TEA))
    e.append(res_h(216, 62, 40, 16, TEA))
    e += [text(216, 46, 'Rf', 12, TEA, 'middle')]
    e.append(wire([(236, 62), (302, 62), (302, 110)], TEA))
    e.append(wire([(p['out'][0], 110), (430, 110)], TEA))
    e += [dot(302, 110), text(436, 104, 'vo', 12, TEA)]
    return wrap(640, 236, e)


def d_opamp():
    e = []
    els, p = opamp(250, 120, 100, 104, ACC)
    e += els
    e += [line(140, p['minus'][1], 250, p['minus'][1], CUR),
          line(140, p['plus'][1], 250, p['plus'][1], CUR),
          text(134, p['minus'][1] + 5, 'u₋', 12, MUT, 'end'),
          text(134, p['plus'][1] + 5, 'u₊', 12, MUT, 'end')]
    e.append(wire([(p['out'][0], 120), (470, 120)], TEA))
    e += [text(476, 114, 'uo', 12, TEA), text(310, 126, 'A → ∞', 12, ACC, 'middle')]
    e.append(text(320, 220, '虚短：u₊ = u₋　虚断：i₊ = i₋ = 0', 12, MUT, 'middle'))
    return wrap(640, 240, e)


def d_oscillator():
    e = []
    e += arrow(40, 110, 128, 110, CUR, size=7) + [text(40, 100, '起振', 11, MUT)]
    e += block(132, 80, 140, 60, '放大器 A', ACC)
    e += [dot(100, 110), line(100, 110, 100, 200, TEA)]
    e.append(wire([(272, 110), (470, 110)], TEA))
    e += [dot(470, 110), text(482, 104, 'u_o', 12, TEA)]
    e += block(300, 174, 124, 52, '反馈网络 F', TEA)
    e.append(wire([(470, 110), (470, 200), (424, 200)], TEA))
    e.append(wire([(300, 200), (100, 200)], TEA))
    e += arrow(100, 178, 100, 132, TEA, size=7)
    e += [text(250, 248, '反馈与原输入同相相加', 12, TEA, 'middle')]
    return wrap(640, 268, e)


def d_power():
    e = []
    e.append(wire([(100, 50), (500, 50)], MUT))
    e += [text(104, 41, '+Vcc', 12, MUT)]
    e.append(wire([(100, 258), (500, 258)], MUT))
    e += [text(104, 282, '−Vcc', 12, MUT)]
    t1, p1 = npn(300, 104, 1.0, ACC)
    e += t1
    e.append(line(p1['c'][0], p1['c'][1], p1['c'][0], 50, ACC))
    e.append(dot(p1['c'][0], 50, ACC))
    t2, p2 = pnp(300, 196, 1.0, TEA)
    e += t2
    e.append(line(p2['c'][0], p2['c'][1], p2['c'][0], 258, TEA))
    e.append(dot(p2['c'][0], 258, TEA))
    e.append(wire([(p1['e'][0], p1['e'][1]), (p1['e'][0], 150)], ACC))
    e.append(wire([(p2['e'][0], p2['e'][1]), (p2['e'][0], 150)], TEA))
    e += [dot(p1['e'][0], 150, ACC)]
    e.append(wire([(p1['b'][0], p1['b'][1]), (250, 104), (250, 196), (p2['b'][0], p2['b'][1])], ACC))
    e += arrow(150, 150, 246, 150, CUR, size=7) + [text(150, 140, 'vi', 12, MUT)]
    e += [dot(250, 150, ACC), text(352, 96, 'VT1 (NPN)', 12, ACC), text(352, 218, 'VT2 (PNP)', 12, TEA)]
    e.append(wire([(p1['e'][0], 150), (470, 150)], TEA))
    e += [text(476, 144, 'vo', 12, TEA)]
    e.append(text(320, 300, 'NPN 管正半周，PNP 管负半周', 12, MUT, 'middle'))
    return wrap(640, 316, e)


def d_semiconductor():
    e = []
    e.append(rect(50, 70, 200, 100, ACC, rx=0, fill=SOFT_A))
    e.append(rect(370, 70, 200, 100, TEA, rx=0, fill=SOFT_T))
    e += [text(150, 58, 'P 型（多子：空穴）', 12.5, ACC, 'middle'),
          text(470, 58, 'N 型（多子：电子）', 12.5, TEA, 'middle')]
    e.append('<rect x="250" y="70" width="120" height="100" fill="none" stroke="%s" stroke-dasharray="5 4"/>' % MUT)
    e += [text(310, 190, '耗尽层', 11.5, MUT, 'middle'),
          text(310, 208, '内建电场阻止进一步扩散', 11, MUT, 'middle')]
    e += arrow(70, 120, 200, 120, ACC, size=7) + [text(70, 110, '空穴 →', 12, ACC)]
    e += arrow(540, 120, 410, 120, TEA, size=7) + [text(474, 110, '← 电子', 12, TEA)]
    e += ['<circle cx="276" cy="96" r="4" fill="%s" stroke="none"/>' % ACC,
          text(276, 88, '+', 11, ACC, 'middle'),
          '<circle cx="344" cy="146" r="4" fill="%s" stroke="none"/>' % TEA,
          text(344, 162, '−', 11, TEA, 'middle')]
    e.append(text(310, 246, '正偏导通，反偏截止', 12, MUT, 'middle'))
    return wrap(640, 264, e)


def d_diode_iv():
    """第二张图：伏安特性曲线，把正向导通、反向截止、反向击穿三段放在一张图里。"""
    e = []
    e += arrow(70, 150, 530, 150, MUT, size=6)
    e += arrow(330, 252, 330, 42, MUT, size=6)
    e += [text(536, 155, 'V', 12.5, MUT), text(338, 44, 'I', 12.5, MUT)]
    # 正向：0.7 V 之前几乎不导通，之后电流指数上升
    e.append(wire([(330, 150), (356, 149), (374, 146), (386, 138), (394, 124),
                   (400, 104), (405, 80), (409, 56), (412, 44)], ACC, 2.2))
    # 反向：极小的饱和电流，到击穿电压后急剧下降
    e.append(wire([(330, 150), (262, 152), (196, 153), (136, 154), (122, 156),
                   (116, 170), (112, 200), (110, 232)], TEA, 2.2))
    e += [line(392, 150, 392, 128, MUT, dash='4 4'), text(398, 166, '0.7 V', 11.5, ACC)]
    e += [line(116, 150, 116, 180, MUT, dash='4 4'), text(108, 142, '击穿电压', 11.5, TEA, 'end')]
    e += [text(440, 100, '正向导通', 12, ACC),
          text(222, 186, '反向截止：漏电流只有 μA 级', 11.5, MUT),
          text(104, 248, '反向击穿', 11.5, TEA, 'middle')]
    e.append(text(330, 278, '稳压管正是工作在击穿区；普通整流管进到这里就烧了', 12, MUT, 'middle'))
    return wrap(640, 290, e)


def d_bjt_output():
    """第二张图：输出特性曲线族，直观区分饱和区、放大区与截止区。"""
    e = []
    e += arrow(110, 230, 500, 230, MUT, size=6)
    e += arrow(110, 230, 110, 42, MUT, size=6)
    e += [text(506, 235, 'VCE', 12, MUT), text(118, 44, 'IC', 12, MUT)]
    curves = [
        ([(110, 230), (128, 212), (140, 208), (148, 206), (240, 205), (360, 204), (470, 203)], 'IB1'),
        ([(110, 230), (132, 188), (150, 178), (162, 176), (250, 174), (365, 172), (470, 170)], 'IB2'),
        ([(110, 230), (136, 156), (156, 142), (172, 138), (260, 135), (370, 132), (470, 129)], 'IB3'),
        ([(110, 230), (140, 118), (162, 98), (182, 92), (270, 88), (375, 84), (470, 80)], 'IB4'),
    ]
    for pts, label in curves:
        e.append(wire(pts, ACC))
        e.append(text(476, pts[-1][1] + 4, label, 11, ACC))
    # IB = 0 的那条就是截止区的边界
    e.append(wire([(110, 230), (470, 228)], MUT))
    e.append(text(476, 220, 'IB=0', 11, MUT))
    # 饱和区与放大区的分界：各条曲线的拐点连线
    e.append(wire([(110, 230), (148, 207), (162, 177), (172, 139), (182, 93), (186, 72)],
                  MUT, dash='5 4'))
    e += [text(140, 250, '饱和区', 11.5, TEA, 'middle'),
          text(330, 250, '放大区：IC ≈ β·IB，几乎不随 VCE 变', 11.5, ACC, 'middle'),
          text(300, 219, '截止区', 11.5, MUT, 'middle')]
    e.append(text(300, 276, '放大区里曲线近似水平——这就是三极管「恒流」的来源', 12, MUT, 'middle'))
    return wrap(640, 288, e)


def d_fet_regions():
    """第二张图：输出特性曲线，把 MOS 的两个身份对应到两个工作区。"""
    e = []
    e += arrow(110, 220, 480, 220, MUT, size=6)
    e += arrow(110, 220, 110, 42, MUT, size=6)
    e += [text(486, 225, 'VDS', 12, MUT), text(118, 44, 'ID', 12, MUT)]
    curves = [
        ([(110, 220), (128, 212), (140, 208), (148, 206), (240, 205), (350, 204), (450, 203)], 'VGS 小'),
        ([(110, 220), (136, 196), (158, 180), (176, 174), (260, 172), (360, 170), (450, 168)], 'VGS ↑'),
        ([(110, 220), (146, 186), (178, 150), (212, 130), (300, 127), (380, 124), (450, 121)], 'VGS 大'),
    ]
    for pts, label in curves:
        e.append(wire(pts, TEA))
        e.append(text(456, pts[-1][1] + 4, label, 11, TEA))
    # 预夹断轨迹：各条曲线的拐点连线
    e.append(wire([(110, 220), (148, 207), (176, 175), (212, 131), (236, 94), (248, 72)],
                  MUT, dash='5 4'))
    e += [text(150, 250, '可变电阻区 → 当开关', 11.5, ACC, 'middle'),
          text(360, 250, '饱和区 → 当恒流源', 11.5, TEA, 'middle')]
    e.append(text(290, 278, '同一只 MOS，落在哪个区决定了它扮演什么角色', 12, MUT, 'middle'))
    return wrap(640, 290, e)


def d_rectify_wave():
    """第二张图：整流与滤波的波形，纹波是电容放电留下的那段斜坡。"""
    e = []
    x0, span, period, amp = 120, 384, 192.0, 34.0
    rows = [(70, '输入', '交流', MUT, ACC),
            (170, '桥式整流后', '脉动直流', ACC, ACC),
            (272, '加电容滤波', '带纹波的直流', TEA, TEA)]
    for y0, left, right, color, _ in rows:
        e.append(line(114, y0, x0 + span + 4, y0, MUT, dash='4 4'))
        e.append(text(40, y0 + 4, left, 12, MUT))
        e.append(text(x0 + span + 14, y0 + 4, right, 11.5, color))
    # 输入正弦
    e.append(wire([(x0 + i * 4, 70 - amp * math.sin(2 * math.pi * i * 4 / period))
                   for i in range(span // 4 + 1)], MUT, 2.0))
    # 全波整流：取绝对值
    e.append(wire([(x0 + i * 4, 170 - amp * abs(math.sin(2 * math.pi * i * 4 / period)))
                   for i in range(span // 4 + 1)], ACC, 2.2))
    # 电容滤波：峰值保持 + 缓慢放电
    pts, held = [], 0.0
    for i in range(span // 4 + 1):
        s = abs(math.sin(2 * math.pi * i * 4 / period))
        held = max(s, held - 0.030)
        pts.append((x0 + i * 4, 272 - amp * held))
    e.append(wire(pts, TEA, 2.2))
    # 纹波标注
    e += [line(452, 272 - amp, 452, 272 - amp * 0.60, MUT, dash='3 3'),
          text(452, 272 - amp - 10, '纹波', 11, TEA, 'middle')]
    e.append(text(300, 322, 'C 越大、负载越轻，纹波越小——代价是开机浪涌电流越大', 12, MUT, 'middle'))
    return wrap(640, 334, e)


def _sine(x0, y0, w, amp, color=CUR, cycles=1.5, phase=0.0, step=3, sw=1.8):
    pts = [(x0 + i, y0 - amp * math.sin(2 * math.pi * cycles * i / w + phase))
           for i in range(0, w + 1, step)]
    return wire(pts, color, sw)


def d_opamp_limits():
    """第二张图：开环增益随频率滚降，闭环增益越高可用带宽越窄。"""
    e = []
    e += arrow(90, 230, 500, 230, MUT, size=6)
    e += arrow(90, 230, 90, 45, MUT, size=6)
    e += [text(506, 235, 'f', 12, MUT), text(98, 47, '|A|', 12, MUT)]
    # 开环：低频平坦，之后每十倍频降 20 dB
    e.append(wire([(90, 60), (140, 60), (470, 228)], ACC, 2.2))
    e.append(text(378, 140, '开环增益', 11, ACC))
    for y, label, fx in ((110, 'Av = 100', 238), (160, 'Av = 20', 336), (210, 'Av = 1', 435)):
        e.append(line(90, y, fx, y, TEA, 2.0))
        e.append(line(fx, y, fx, 230, MUT, dash='3 3'))
        e.append(text(100, y - 6, label, 11, TEA))
    e += [text(238, 248, 'f1', 11, MUT, 'middle'),
          text(336, 248, 'f2', 11, MUT, 'middle'),
          text(435, 248, 'f3', 11, MUT, 'middle')]
    e.append(text(295, 272, '闭环增益每降 10 倍，带宽就宽 10 倍——两者的乘积是常数', 12, MUT, 'middle'))
    return wrap(640, 284, e)


def d_integrator_wave():
    """第二张图：同一个方波，经积分器变三角波，经微分器变尖脉冲。"""
    e = []
    for y0, left in ((70, '方波输入'), (170, '积分输出'), (266, '微分输出')):
        e.append(line(124, y0, 500, y0, MUT, dash='4 4'))
        e.append(text(40, y0 + 4, left, 12, MUT))
    e.append(wire([(130, 40), (220, 40), (220, 100), (310, 100), (310, 40),
                   (400, 40), (400, 100), (490, 100)], MUT, 2.0))
    e.append(wire([(130, 140), (220, 200), (310, 140), (400, 200), (490, 140)], ACC, 2.2))
    e.append(wire([(130, 266), (218, 266), (220, 236), (222, 266), (308, 266), (310, 296),
                   (312, 266), (398, 266), (400, 236), (402, 266), (488, 266),
                   (490, 296), (492, 266)], TEA, 2.2))
    e += [text(508, 74, '跳变', 11.5, MUT),
          text(508, 174, '三角波', 11.5, ACC),
          text(508, 270, '尖脉冲', 11.5, TEA)]
    e.append(text(310, 326, '积分把跳变磨平，微分把跳变放大——所以微分器对噪声特别敏感',
                  12, MUT, 'middle'))
    return wrap(640, 338, e)


def d_feedback_topologies():
    """第二张图：四种组态按「采样什么」和「怎么比较」两个维度排开。"""
    e = []
    e += [text(275, 54, '串联比较', 12, MUT, 'middle'),
          text(585, 54, '并联比较', 12, MUT, 'middle'),
          text(40, 114, '电压采样', 12, MUT),
          text(40, 214, '电流采样', 12, MUT)]
    cells = [
        (130, 70, '电压串联', '稳定输出电压', '输入电阻 ↑，输出电阻 ↓', ACC),
        (440, 70, '电压并联', '稳定输出电压', '输入电阻 ↓，输出电阻 ↓', ACC),
        (130, 170, '电流串联', '稳定输出电流', '输入电阻 ↑，输出电阻 ↑', TEA),
        (440, 170, '电流并联', '稳定输出电流', '输入电阻 ↓，输出电阻 ↑', TEA),
    ]
    for x, y, title, l1, l2, color in cells:
        e.append(rect(x, y, 290, 80, color, fill=SOFT_A if color == ACC else SOFT_T))
        e.append(text(x + 145, y + 26, title, 13, color, 'middle', weight='600'))
        e.append(text(x + 145, y + 48, l1, 11.5, MUT, 'middle'))
        e.append(text(x + 145, y + 68, l2, 11.5, MUT, 'middle'))
    e.append(text(430, 276, '采样方式决定稳住什么，比较方式决定输入电阻往哪边变',
                  12, MUT, 'middle'))
    return wrap(760, 288, e)


def d_filter_responses():
    """第二张图：低通与高通的幅频特性放在同一张对数坐标上。"""
    e = []
    e += arrow(90, 210, 500, 210, MUT, size=6)
    e += arrow(90, 210, 90, 48, MUT, size=6)
    e += [text(506, 215, 'f（对数）', 12, MUT), text(98, 50, '|H|', 12, MUT)]
    e += [line(90, 80, 480, 80, MUT, dash='4 4'), text(486, 76, '0 dB', 11, MUT)]
    e += [line(90, 96, 480, 96, MUT, dash='4 4'), text(86, 100, '−3 dB', 11, MUT, 'end')]
    e.append(wire([(90, 80), (200, 80), (228, 86), (240, 96), (268, 114),
                   (330, 146), (395, 174), (470, 200)], ACC, 2.2))
    e.append(wire([(110, 200), (180, 174), (248, 146), (288, 114), (300, 96),
                   (312, 86), (340, 80), (470, 80)], TEA, 2.2))
    e += [line(240, 96, 240, 210, MUT, dash='3 3'), text(240, 228, 'fc 低通', 11, ACC, 'middle'),
          line(300, 96, 300, 210, MUT, dash='3 3'), text(300, 246, 'fc 高通', 11, TEA, 'middle')]
    e += [text(126, 72, '低通', 12, ACC), text(432, 72, '高通', 12, TEA),
          text(392, 150, '−20 dB/十倍频', 11, MUT)]
    e.append(text(290, 272, '带通就是把两条曲线串起来，只留中间重叠的那一段', 12, MUT, 'middle'))
    return wrap(640, 284, e)


def d_cascade_bw():
    """第二张图：级数越多增益越高，−3 dB 频率却越往左挪。"""
    e = []
    e += arrow(90, 220, 490, 220, MUT, size=6)
    e += arrow(90, 220, 90, 45, MUT, size=6)
    e += [text(496, 225, 'f', 12, MUT), text(98, 40, '增益', 12, MUT)]
    stages = [
        ([(90, 170), (320, 170), (348, 176), (360, 186), (392, 204), (430, 218)], 170, 360, '1 级'),
        ([(90, 120), (250, 120), (278, 126), (290, 136), (330, 166), (380, 198), (420, 218)], 120, 290, '2 级'),
        ([(90, 70), (210, 70), (238, 76), (250, 86), (295, 128), (345, 172), (395, 210)], 70, 250, '3 级'),
    ]
    for pts, lvl, fx, label in stages:
        e.append(wire(pts, ACC, 2.0))
        e.append(text(100, lvl - 6, label, 11, ACC))
        e.append(line(fx, lvl + 16, fx, 220, MUT, dash='3 3'))
    e += [text(360, 238, 'fH1', 11, MUT, 'middle'),
          text(290, 238, 'fH2', 11, MUT, 'middle'),
          text(250, 254, 'fH3', 11, MUT, 'middle')]
    e.append(text(280, 282, '增益按次方往上涨，带宽却一路缩窄——这就是「增益越高越难做宽」',
                  12, MUT, 'middle'))
    return wrap(640, 294, e)


def d_diff_cm_dm():
    """第二张图：同一个差分对，差模被放大、共模被抵消。"""
    e = []
    rows = [(80, '差模输入', math.pi, 30, ACC, '按 Ad 放大'),
            (200, '共模输入', 0.0, 3, TEA, '几乎被抵消')]
    for y0, left, phase2, out_amp, color, note in rows:
        e.append(text(40, y0 + 4, left, 12, MUT))
        e.append(_sine(130, y0 - 18, 110, 16, ACC, phase=0.0))
        e.append(text(122, y0 - 14, 'v1', 11, ACC, 'end'))
        e.append(_sine(130, y0 + 18, 110, 16, TEA, phase=phase2))
        e.append(text(122, y0 + 22, 'v2', 11, TEA, 'end'))
        e += arrow(250, y0, 286, y0, MUT, size=6)
        e.append(rect(290, y0 - 22, 110, 44, color, fill=SOFT_A if color == ACC else SOFT_T))
        e.append(text(345, y0 + 4, '差分对', 12.5, color, 'middle'))
        e += arrow(402, y0, 438, y0, MUT, size=6)
        e.append(_sine(445, y0, 120, out_amp, color))
        e.append(text(575, y0 + 4, note, 11.5, color))
    e.append(text(330, 262, 'CMRR = Ad / Ac：尾电流源越接近理想恒流，Ac 越小、CMRR 越高',
                  12, MUT, 'middle'))
    return wrap(760, 274, e)


def d_osc_startup():
    """第二张图：从噪声起振到稳幅，环路增益从大于 1 回落到 1。"""
    e = []
    e += arrow(90, 230, 500, 230, MUT, size=6)
    e += arrow(90, 230, 90, 48, MUT, size=6)
    e += [text(506, 235, 't', 12, MUT), text(98, 50, 'vo', 12, MUT)]
    base, top = 140, 72.0
    osc, up, dn = [], [], []
    for i in range(0, 401, 2):
        x = 95 + i
        env = top * (1 - math.exp(-i / 105.0))
        osc.append((x, base - env * math.sin(2 * math.pi * i / 26.0)))
        up.append((x, base - env))
        dn.append((x, base + env))
    e.append(wire(up, MUT, 1.3, dash='4 4'))
    e.append(wire(dn, MUT, 1.3, dash='4 4'))
    e.append(wire(osc, ACC, 1.8))
    e.append(line(300, 56, 300, 224, MUT, dash='4 4'))
    e += [text(195, 66, '起振：|AF| 略大于 1', 11.5, ACC, 'middle'),
          text(408, 66, '稳幅：非线性让 |AF| 回到 1', 11.5, TEA, 'middle')]
    e.append(text(295, 264, '没有稳幅环节就会一直长到削顶——波形失真，频率也跟着漂',
                  12, MUT, 'middle'))
    return wrap(640, 276, e)


def d_thermal_chain():
    """第二张图：结到环境的三段热阻串联，和电阻分压完全同构。"""
    e = []
    e += arrow(58, 73, 106, 73, ACC, size=6)
    e.append(text(56, 60, '管耗 PT', 11, ACC))
    chain = [(110, 90, '结 Tj', ACC, SOFT_A), (280, 90, '壳 Tc', ACC, SOFT_A),
             (450, 110, '散热片 Ts', TEA, SOFT_T), (640, 90, '环境 Ta', MUT, SURF)]
    for x, w, label, color, fill in chain:
        e.append(rect(x, 50, w, 46, color, fill=fill))
        e.append(text(x + w / 2, 78, label, 12.5, color, 'middle'))
    for cx, label in ((240, 'Rjc'), (410, 'Rcs'), (600, 'Rsa')):
        e += [line(cx - 40, 73, cx - 26, 73, MUT), res_h(cx, 73, 52, 18, MUT),
              line(cx + 26, 73, cx + 40, 73, MUT), text(cx, 56, label, 11, MUT, 'middle')]
    e.append(text(395, 130, 'Tj = Ta + PT × (Rjc + Rcs + Rsa)', 13, ACC, 'middle'))
    e += [text(395, 156, '三段热阻串联：哪一段最大，就卡在哪一段', 12, MUT, 'middle'),
          text(395, 180, 'TO-220 裸管约 60 ℃/W，加上散热片能降到个位数', 11.5, MUT, 'middle')]
    return wrap(760, 192, e)


def d_buck_wave():
    """第二张图：Buck 的三条波形，占空比怎么变成输出电压。"""
    e = []
    for y0, left in ((66, '开关节点'), (170, '电感电流'), (258, '输出电压')):
        e.append(text(40, y0 + 4, left, 12, MUT))
    e.append(wire([(140, 36), (200, 36), (200, 96), (290, 96), (290, 36), (350, 36),
                   (350, 96), (440, 96), (440, 36), (500, 36), (500, 96), (515, 96)], MUT, 2.0))
    e += [text(170, 26, 'Ton', 11, ACC, 'middle'), text(245, 26, 'Toff', 11, MUT, 'middle'),
          text(524, 70, '0 或 Vin', 11, MUT)]
    e.append(line(136, 169, 515, 169, MUT, dash='4 4'))
    e.append(wire([(140, 186), (200, 152), (290, 186), (350, 152), (440, 186),
                   (500, 152), (515, 158)], ACC, 2.2))
    e.append(text(524, 173, '平均值 = Io', 11, ACC))
    e.append(line(136, 258, 515, 258, MUT, dash='4 4'))
    e.append(wire([(140, 261), (200, 255), (290, 261), (350, 255), (440, 261),
                   (500, 255), (515, 257)], TEA, 2.2))
    e.append(text(524, 262, 'Vo = D × Vin', 11, TEA))
    e.append(text(300, 310, '调占空比就是调输出电压；开关只停在「全通」和「全断」两态，所以效率高',
                  12, MUT, 'middle'))
    return wrap(700, 322, e)


def d_555_astable():
    """第二张图：电容在 1/3 与 2/3 Vcc 之间来回，输出跟着翻转。"""
    e = []
    e.append(text(40, 90, '电容电压', 12, MUT))
    e.append(text(40, 220, '输出', 12, MUT))
    e += [line(130, 52, 505, 52, MUT, dash='4 4'), text(511, 56, '2/3 Vcc', 11, ACC),
          line(130, 108, 505, 108, MUT, dash='4 4'), text(511, 112, '1/3 Vcc', 11, TEA)]
    segs = [(130, 220, 108, 52), (220, 270, 52, 108), (270, 360, 108, 52),
            (360, 410, 52, 108), (410, 500, 108, 52)]
    pts = []
    for xa, xb, ya, yb in segs:
        for i in range(0, int(xb - xa) + 1, 3):
            t = i / float(xb - xa)
            pts.append((xa + i, yb + (ya - yb) * math.exp(-2.6 * t)))
    e.append(wire(pts, ACC, 2.2))
    e.append(wire([(130, 190), (220, 190), (220, 240), (270, 240), (270, 190), (360, 190),
                   (360, 240), (410, 240), (410, 190), (500, 190)], TEA, 2.2))
    e += [text(506, 194, '高电平', 11, TEA), text(506, 244, '低电平', 11, MUT)]
    e.append(text(300, 290, '充电要经过 R1+R2，放电只经过 R2——所以占空比天生大于 50%',
                  12, MUT, 'middle'))
    return wrap(640, 302, e)


def d_bjt_loadline():
    """第二张图：直流负载线上 Q 点的三种位置，对应三种波形结局。"""
    e = []
    e += arrow(100, 232, 470, 232, MUT, size=6)
    e += arrow(100, 232, 100, 48, MUT, size=6)
    e += [text(476, 237, 'VCE', 12, MUT), text(108, 50, 'IC', 12, MUT)]
    e.append(wire([(120, 60), (430, 230)], ACC, 2.2))
    e.append(text(136, 54, '直流负载线', 11, ACC))
    marks = [(182, 94, 'Q 偏高', TEA), (275, 145, 'Q 居中', ACC), (368, 196, 'Q 偏低', MUT)]
    for x, y, label, color in marks:
        e.append(dot(x, y, color, 4.2))
        e.append(text(x + 10, y - 8, label, 11, color))
    panels = [(100, '饱和失真：削底', TEA, 'lo'),
              (250, '不失真，摆幅最大', ACC, None),
              (400, '截止失真：削顶', MUT, 'hi')]
    for x0, label, color, clip in panels:
        pts = []
        for i in range(0, 121, 3):
            y = 294 - 26 * math.sin(2 * math.pi * i / 120.0)
            if clip == 'lo':
                y = min(y, 308)
            elif clip == 'hi':
                y = max(y, 280)
            pts.append((x0 + i, y))
        e.append(wire(pts, color, 2.0))
        e.append(text(x0 + 60, 336, label, 11, color, 'middle'))
    e.append(text(300, 364, '负载线的斜率由 Rc 决定，Q 点落在线上哪里由偏置决定——两回事',
                  12, MUT, 'middle'))
    return wrap(640, 376, e)


def d_three_configs():
    """第二张图：三种组态的区别只是哪个极当公共端。"""
    e = []
    layout = [
        (40, '共射', ('输入', ACC), ('输出', TEA), ('公共', MUT), '电压增益大，输出反相'),
        (270, '共集', ('输入', ACC), ('公共', MUT), ('输出', TEA), '增益≈1，做缓冲级'),
        (500, '共基', ('公共', MUT), ('输出', TEA), ('输入', ACC), '高频特性好，Ri 小'),
    ]
    for x, title, base_t, coll_t, emit_t, note in layout:
        e.append(rect(x, 56, 220, 170, ACC if title == '共射' else TEA,
                      fill=SOFT_A if title == '共射' else SOFT_T))
        e.append(text(x + 110, 80, title, 13.5, CUR, 'middle', weight='600'))
        sym, port = npn(x + 80, 134, 0.85, CUR, circle=False)
        e += sym
        bx, by = port['b']
        cx, cy = port['c']
        ex, ey = port['e']
        e.append(line(bx - 22, by, bx, by, base_t[1]))
        e.append(text(bx - 26, by + 4, base_t[0], 11, base_t[1], 'end'))
        e.append(line(cx, cy, cx + 30, cy - 12, coll_t[1]))
        e.append(text(cx + 34, cy - 8, coll_t[0], 11, coll_t[1]))
        e.append(line(ex, ey, ex + 30, ey + 12, emit_t[1]))
        e.append(text(ex + 34, ey + 16, emit_t[0], 11, emit_t[1]))
        e.append(text(x + 110, 212, note, 11, MUT, 'middle'))
    e.append(text(380, 252, '「共什么」说的就是哪个极是公共端，输入输出各占剩下两个',
                  12, MUT, 'middle'))
    return wrap(760, 264, e)


def d_three_passes():
    """第二张图：同一张原理图算三遍，差别只在电容当什么。"""
    e = []
    panels = [
        (40, '直流通路', 'open', ACC, SOFT_A, '电容开路、电感短路', '求 IC、VCE', 'f = 0'),
        (280, '交流通路', 'short', TEA, SOFT_T, '电容短路、电源接地', '求 Av、Ri、Ro', '中频'),
        (520, '瞬态过程', 'keep', MUT, SURF, '电容电感都保留', '看波形怎么变', '极低或极高 f'),
    ]
    for x, title, kind, color, fill, l1, l2, l3 in panels:
        e.append(rect(x, 56, 220, 168, color, fill=fill))
        e.append(text(x + 110, 80, title, 13.5, color, 'middle', weight='600'))
        e.append(line(x + 42, 118, x + 64, 118, MUT))
        e += cap_h(x + 70, 118, color=MUT)
        e.append(line(x + 76, 118, x + 88, 118, MUT))
        e += arrow(x + 92, 118, x + 124, 118, MUT, size=6)
        if kind == 'open':
            e += [line(x + 134, 118, x + 152, 118, color), line(x + 172, 118, x + 190, 118, color)]
        elif kind == 'short':
            e.append(line(x + 134, 118, x + 190, 118, color, 2.4))
        else:
            e.append(line(x + 134, 118, x + 156, 118, color))
            e += cap_h(x + 162, 118, color=color)
            e.append(line(x + 168, 118, x + 190, 118, color))
        e += [text(x + 110, 150, l1, 11.5, MUT, 'middle'),
              text(x + 110, 174, l2, 11.5, color, 'middle'),
              text(x + 110, 200, l3, 11, MUT, 'middle')]
    e.append(text(380, 250, '三张图的差别只有一句话：电容当什么', 12, MUT, 'middle'))
    return wrap(760, 262, e)


def _nand(x, y, h=44, color=ACC):
    """与非门 = 与门 + 输出端小圆圈。返回 (元素, 输出点 x)。"""
    r = h / 2.0
    els = and_gate(x, y, h, color)
    out = x + 22 + r
    els.append('<circle cx="%s" cy="%s" r="6" stroke="%s" fill="%s"/>'
               % (n(out + 6), n(y), color, SURF))
    return els, out + 12


def d_number_bases():
    """数制转换：同一个数的四种写法，以及二进制按四位分组转十六进制。"""
    e = []
    e.append(text(40, 76, '同一个数', 12, MUT))
    for x, w, s, color in ((150, 150, '十进制 45', MUT), (320, 180, '二进制 101101', ACC),
                           (520, 140, '八进制 55', MUT), (680, 160, '十六进制 2D', TEA)):
        e.append(rect(x, 56, w, 38, color, fill=SURF))
        e.append(text(x + w / 2, 80, s, 12.5, color, 'middle'))
    e.append(text(40, 146, '分组法', 12, MUT))
    bits = '00101101'
    for i, b in enumerate(bits):
        x = 150 + i * 38 + (32 if i >= 4 else 0)
        e.append(rect(x, 122, 34, 40, ACC if i < 2 else CUR, fill=SOFT_A if i < 2 else SURF))
        e.append(text(x + 17, 147, b, 13, CUR, 'middle'))
    e.append('<rect x="146" y="118" width="156" height="48" rx="6" fill="none" '
             'stroke="%s" stroke-dasharray="5 4"/>' % MUT)
    e.append('<rect x="326" y="118" width="156" height="48" rx="6" fill="none" '
             'stroke="%s" stroke-dasharray="5 4"/>' % MUT)
    for cx, ch in ((224, '2'), (404, 'D')):
        e += arrow(cx, 168, cx, 186, MUT, size=6)
        e.append(text(cx, 208, ch, 16, TEA, 'middle', weight='600'))
    e.append(text(150, 106, '左侧补零', 11, ACC))
    e.append(text(420, 244, '整数侧从右往左四位一组，不足补零；八进制同理，只是三位一组',
                  12, MUT, 'middle'))
    return wrap(860, 256, e)


def d_twos_complement_ring():
    """4 位补码排成一个环：加法就是顺时针走，跨过接缝就是溢出。"""
    e = []
    cx, cy, r = 300, 160, 96
    for i in range(16):
        a = math.radians(-90 + i * 22.5)
        ca, sa = math.cos(a), math.sin(a)
        e.append(line(cx + r * ca, cy + r * sa, cx + (r + 9) * ca, cy + (r + 9) * sa, MUT))
        val = i if i <= 7 else i - 16
        e.append(text(cx + (r + 26) * ca, cy + (r + 26) * sa + 4,
                      str(val), 11, ACC if val >= 0 else TEA, 'middle'))
    e.append('<circle cx="%s" cy="%s" r="%s" stroke="%s" fill="none"/>' % (cx, cy, r, MUT))
    e += [text(cx, 152, '4 位补码', 13, CUR, 'middle', weight='600'),
          text(cx, 176, '−8 ~ +7', 11.5, MUT, 'middle')]
    # +7 与 −8 之间的接缝
    ab = math.radians(78.75)
    cb, sb = math.cos(ab), math.sin(ab)
    e.append(line(cx + (r - 20) * cb, cy + (r - 20) * sb,
                  cx + (r + 20) * cb, cy + (r + 20) * sb, TEA, 3.0))
    e.append(line(cx + (r + 20) * cb, cy + (r + 20) * sb, 348, 288, TEA))
    e.append(text(354, 292, '+7 / −8 接缝', 11.5, TEA))
    # 5 + 4：顺时针走四格，落到 −7
    arc = []
    for k in range(0, 91, 6):
        a = math.radians(22.5 + k)
        arc.append((cx + 70 * math.cos(a), cy + 70 * math.sin(a)))
    e.append(wire(arc, ACC, 2.2))
    e.append(head(arc[-1][0], arc[-1][1], 202, ACC, 8))
    e.append(text(cx, 318, '加法就是沿圆周顺时针走：5 + 4 走了四格，落到 −7', 12, MUT, 'middle'))
    e.append(text(cx, 342, '溢出看的是有没有跨过这条接缝，和最高位有没有进位是两回事',
                  11.5, MUT, 'middle'))
    return wrap(640, 354, e)


def d_nand_universal():
    """与非门是完备集：只用它就能搭出非、与、或。"""
    e = []
    # ① 非门：两个输入接在一起
    e.append(text(40, 76, '① 非门', 12, MUT))
    e += [line(130, 72, 170, 72, ACC), dot(170, 72, ACC),
          line(170, 72, 180, 58, ACC), line(170, 72, 180, 86, ACC),
          text(126, 76, 'A', 12, ACC, 'end')]
    els, out = _nand(180, 72, 44, CUR)
    e += els
    e += [line(out, 72, out + 50, 72, TEA), text(out + 56, 76, '= 非 A', 12, TEA)]
    # ② 与门：与非再取非
    e.append(text(40, 164, '② 与门', 12, MUT))
    e += [line(130, 148, 180, 148, ACC), line(130, 172, 180, 172, ACC),
          text(126, 152, 'A', 12, ACC, 'end'), text(126, 176, 'B', 12, ACC, 'end')]
    els, out1 = _nand(180, 160, 44, CUR)
    e += els
    e += [line(out1, 160, out1 + 20, 160, CUR), dot(out1 + 20, 160, CUR),
          line(out1 + 20, 160, out1 + 30, 146, CUR), line(out1 + 20, 160, out1 + 30, 174, CUR)]
    els, out2 = _nand(out1 + 30, 160, 44, CUR)
    e += els
    e += [line(out2, 160, out2 + 50, 160, TEA), text(out2 + 56, 164, '= A · B', 12, TEA)]
    # ③ 或门：两个输入各自取非，再与非
    e.append(text(40, 254, '③ 或门', 12, MUT))
    for y, lab in ((228, 'A'), (278, 'B')):
        e += [line(130, y, 152, y, ACC), dot(152, y, ACC),
              line(152, y, 162, y - 10, ACC), line(152, y, 162, y + 10, ACC),
              text(126, y + 4, lab, 12, ACC, 'end')]
        els, o = _nand(162, y, 34, CUR)
        e += els
        e.append(line(o, y, 250, y, CUR))
    els, out3 = _nand(250, 253, 60, CUR)
    e += els
    e += [line(out3, 253, out3 + 50, 253, TEA), text(out3 + 56, 257, '= A + B', 12, TEA)]
    e.append(text(330, 330, '与非门是完备集：只靠它就能搭出全部逻辑，这也是 74 系列大量用它的原因',
                  12, MUT, 'middle'))
    return wrap(700, 342, e)


def d_logic_levels():
    """TTL 与 CMOS 的电平区间：中间那段缺口就是必须加上拉的原因。"""
    e = []

    def yv(v):
        return 250 - v * 38.0

    e.append(line(80, yv(5), 80, yv(0), MUT))
    for v in range(6):
        e += [line(76, yv(v), 80, yv(v), MUT),
              text(72, yv(v) + 4, '%dV' % v, 10.5, MUT, 'end')]
    cols = [(110, 'TTL 输出', (5, 2.4), (0.4, 0)),
            (240, 'TTL 输入', (5, 2.0), (0.8, 0)),
            (400, 'CMOS 输出', (5, 4.44), (0.5, 0)),
            (530, 'CMOS 输入', (5, 3.5), (1.5, 0))]
    for x, title, hi, lo in cols:
        e.append(text(x + 45, 44, title, 11.5, MUT, 'middle'))
        e.append(rect(x, yv(hi[0]), 90, yv(hi[1]) - yv(hi[0]), ACC, rx=4, fill=SOFT_A))
        e.append(rect(x, yv(lo[0]), 90, yv(lo[1]) - yv(lo[0]), TEA, rx=4, fill=SOFT_T))
    e += [line(200, yv(2.4), 648, yv(2.4), MUT, dash='3 3'),
          line(620, yv(3.5), 648, yv(3.5), MUT, dash='3 3'),
          line(648, yv(2.4), 648, yv(3.5), TEA, 3.0),
          text(656, (yv(2.4) + yv(3.5)) / 2 + 4, '差这一段', 11, TEA)]
    e.append(text(360, 282, 'TTL 输出高电平最低只有 2.4 V，CMOS 却要 3.5 V 才认作高',
                  12, ACC, 'middle'))
    e.append(text(360, 304, '所以 TTL 驱动 CMOS 要加上拉电阻；反过来 CMOS 驱动 TTL 没问题',
                  12, MUT, 'middle'))
    return wrap(760, 316, e)


def d_hazard_wave():
    """竞争冒险：同一信号走两条延迟不同的路径，交界处冒出毛刺。"""
    e = []
    e += [text(40, 80, 'A', 12, MUT), text(40, 160, '非 A', 12, MUT),
          text(40, 240, 'F = A · 非 A', 12, MUT)]
    e.append(wire([(130, 96), (250, 96), (250, 56), (490, 56)], ACC, 2.2))
    e.append(wire([(130, 136), (280, 136), (280, 176), (490, 176)], TEA, 2.2))
    e.append(wire([(130, 256), (250, 256), (250, 216), (280, 216), (280, 256), (490, 256)],
                  MUT, 2.2))
    e += [line(250, 196, 280, 196, TEA), text(265, 192, '门延迟', 11, TEA, 'middle'),
          text(292, 222, '毛刺', 11, TEA)]
    e.append(text(300, 296, '理论上 A · 非A 恒等于 0，但两条路径延迟不同，交界处会冒出一个毛刺',
                  12, MUT, 'middle'))
    e.append(text(300, 318, '消除办法：补冗余项、加滤波，或者改用同步时序让毛刺落在采样时刻之外',
                  11.5, MUT, 'middle'))
    return wrap(640, 330, e)


def d_carry_delay():
    """行波进位的延迟一级级累加，超前进位用更多门换恒定延迟。"""
    e = []
    e.append(text(40, 102, '行波进位', 12, MUT))
    xs = [140, 290, 440, 590]
    e += arrow(100, 98, 140, 98, MUT, size=6)
    for i, x in enumerate(xs):
        e.append(rect(x, 70, 110, 56, ACC, fill=SOFT_A))
        e.append(text(x + 55, 102, 'FA%d' % i, 13, ACC, 'middle'))
        e.append(text(x + 55, 152, '%dΔ' % (2 * (i + 1)), 12, TEA, 'middle'))
        if i < 3:
            e += arrow(x + 110, 98, x + 150, 98, MUT, size=6)
    e += arrow(700, 98, 736, 98, MUT, size=6)
    e.append(text(420, 182, '进位要一级一级往上传：4 位要 8Δ，32 位就是 64Δ', 12, MUT, 'middle'))
    e.append(text(40, 222, '超前进位', 12, MUT))
    e.append(rect(140, 198, 560, 46, TEA, fill=SOFT_T))
    e.append(text(420, 226, '由 A、B 并行算出所有进位，4 位只要 3Δ', 12.5, TEA, 'middle'))
    e.append(text(420, 276, '行波进位的延迟随位数线性增长，超前进位用更多的门换来几乎恒定的延迟',
                  12, MUT, 'middle'))
    return wrap(800, 288, e)


def d_mux():
    """4 选 1 数据选择器：选择端决定哪一路数据被接到输出。"""
    e = []
    e.append('<path d="M200 76 L200 224 L286 196 L286 104 Z" stroke="%s" fill="%s"/>'
             % (ACC, SOFT_A))
    e.append(text(243, 154, '4 选 1', 12, ACC, 'middle'))
    for k in range(4):
        y = 106 + k * 30
        e.append(line(130, y, 200, y, CUR))
        e.append(text(126, y + 4, 'D%d' % k, 11.5, CUR, 'end'))
    e += [line(286, 150, 350, 150, TEA), text(356, 154, 'Y', 12.5, TEA)]
    for x, lab in ((222, 'S1'), (258, 'S0')):
        e.append(line(x, 224, x, 258, ACC))
        e.append(text(x, 276, lab, 11, ACC, 'middle'))
    for k in range(4):
        e.append(text(400, 110 + k * 24, 'S1S0 = %s → Y = D%d' % (format(k, '02b'), k),
                      11.5, MUT))
    e.append(text(320, 318, '选择端有 n 位就能选 2ⁿ 路，它本质上是一个受控的多路开关',
                  12, MUT, 'middle'))
    e.append(text(320, 340, '把 D 端直接接 0 或 1，一个选择器就能实现任意 n 变量逻辑函数',
                  11.5, MUT, 'middle'))
    return wrap(640, 352, e)


def d_quantize():
    """量化误差：阶梯逼近连续波形，差值就是代价。"""
    e = []
    e.append(text(40, 164, '模拟信号', 12, MUT))
    e.append(text(40, 304, '量化误差', 12, MUT))
    levels = [90 + k * 20 for k in range(8)]
    for ly in levels:
        e.append(line(126, ly, 524, ly, MUT, dash='2 5'))
    e.append(text(530, 94, '量化级', 11, MUT))

    def f(x):
        return 160 - 65 * math.sin(2 * math.pi * (x - 130) / 260.0)

    e.append(wire([(x, f(x)) for x in range(130, 521, 4)], ACC, 2.0))
    steps, errs = [], []
    for s in range(130, 521, 30):
        q = min(levels, key=lambda ly: abs(ly - f(s + 15)))
        steps += [(s, q), (min(s + 30, 520), q)]
        errs += [(s, 300 + (q - f(s + 15)) * 1.6), (min(s + 30, 520), 300 + (q - f(s + 15)) * 1.6)]
    e.append(wire(steps, TEA, 2.2))
    e.append(line(126, 300, 524, 300, MUT, dash='4 4'))
    e.append(wire(errs, MUT, 1.8))
    e.append(text(320, 348, '量化误差最大是半个刻度：位数每加 1 位，误差减半、信噪比约升 6 dB',
                  12, MUT, 'middle'))
    e.append(text(320, 370, '这是模数转换的第一笔代价，采样率则决定了能还原多高的频率',
                  11.5, MUT, 'middle'))
    return wrap(640, 382, e)


def _square(x0, x1, period, hi, lo, duty=0.5, first_hi=True):
    """从 x0 到 x1 的方波点列，first_hi 决定起始电平。"""
    pts, x, up = [], x0, first_hi
    pts.append((x, hi if up else lo))
    while x < x1:
        seg = period * (duty if up else 1 - duty)
        nx = min(x + seg, x1)
        pts.append((nx, hi if up else lo))
        if nx >= x1:
            break
        up = not up
        pts.append((nx, hi if up else lo))
        x = nx
    return pts


def d_latch_vs_ff():
    """电平触发与边沿触发：同样的 D 和 CLK，输出完全不同。"""
    e = []
    for y, lab in ((80, 'CLK'), (160, 'D'), (240, 'Q 锁存器'), (320, 'Q 触发器')):
        e.append(text(40, y, lab, 12, MUT))
    e.append(wire([(130, 96), (180, 96), (180, 56), (260, 56), (260, 96), (340, 96),
                   (340, 56), (420, 56), (420, 96), (500, 96)], MUT, 2.0))
    e.append(wire([(130, 176), (160, 176), (160, 136), (290, 136), (290, 176), (360, 176),
                   (360, 136), (470, 136), (470, 176), (500, 176)], CUR, 2.0))
    e.append(wire([(130, 256), (180, 256), (180, 216), (340, 216), (340, 256), (360, 256),
                   (360, 216), (500, 216)], ACC, 2.2))
    e.append(wire([(130, 336), (180, 336), (180, 296), (340, 296), (340, 336), (500, 336)],
                  TEA, 2.2))
    for x in (180, 340):
        e.append(line(x, 46, x, 346, MUT, dash='3 4'))
    e += [text(506, 240, '高电平期间透明', 11, ACC), text(506, 320, '只在上升沿采样', 11, TEA)]
    e.append(text(300, 382, '锁存器在 CLK 高电平期间一直跟着 D 变，触发器只认那一个瞬间',
                  12, MUT, 'middle'))
    e.append(text(300, 404, '所以同步设计几乎只用边沿触发：采样时刻唯一，时序才算得准',
                  11.5, MUT, 'middle'))
    return wrap(640, 416, e)


def d_state_encoding():
    """三种状态编码：用触发器数量换译码复杂度。"""
    e = []
    cols = [
        (40, '二进制编码', ACC, SOFT_A, '000 → 001 → 010 → 011',
         '触发器最少（log₂N）', '相邻可能同时变多位', '译码逻辑最复杂'),
        (270, '格雷码', TEA, SOFT_T, '000 → 001 → 011 → 010',
         '触发器一样少', '相邻只变 1 位', '不易产生竞争冒险'),
        (500, '独热码', MUT, SURF, '0001 → 0010 → 0100',
         '触发器 = 状态数', '每次变 2 位', '译码最简，可直接当输出'),
    ]
    for x, title, color, fill, codes, l1, l2, l3 in cols:
        e.append(rect(x, 56, 220, 170, color, fill=fill))
        e.append(text(x + 110, 82, title, 13.5, color, 'middle', weight='600'))
        e.append(text(x + 110, 112, codes, 11, CUR, 'middle'))
        for i, s in enumerate((l1, l2, l3)):
            e.append(text(x + 110, 144 + i * 26, s, 11.5, MUT, 'middle'))
    e.append(text(380, 254, '本质是拿触发器数量换译码逻辑——FPGA 里触发器便宜，所以常选独热码',
                  12, MUT, 'middle'))
    return wrap(760, 266, e)


def d_shift_register():
    """移位寄存器：每来一个时钟，整排数据右移一位。"""
    e = []
    e.append(text(44, 84, '串行输入', 12, ACC))
    e += arrow(116, 80, 168, 80, ACC, size=6)
    centers = []
    for i in range(4):
        x = 170 + i * 110
        centers.append(x + 45)
        e.append(rect(x, 56, 90, 46, ACC, fill=SOFT_A))
        e.append(text(x + 45, 85, 'Q%d' % i, 13, ACC, 'middle'))
        if i < 3:
            e += arrow(x + 90, 80, x + 110, 80, MUT, size=6)
    e += arrow(590, 80, 636, 80, TEA, size=6)
    e.append(text(642, 84, '串行输出', 12, TEA))
    rows = [('初始', '0000'), ('CLK 1', '1000'), ('CLK 2', '0100'),
            ('CLK 3', '1010'), ('CLK 4', '1101')]
    e.append(text(60, 140, '输入 1、0、1、1', 11.5, MUT))
    for r, (lab, bits) in enumerate(rows):
        y = 168 + r * 24
        e.append(text(60, y, lab, 11.5, MUT))
        for c, b in enumerate(bits):
            e.append(text(centers[c], y, b, 12.5, ACC if b == '1' else MUT, 'middle'))
    e.append(text(360, 310, '每来一个时钟，整排右移一位，新数据从左边挤进来', 12, MUT, 'middle'))
    e.append(text(360, 332, '连续四拍之后，串行来的 1011 就并排躺在四个 Q 上——串并转换就是这么做的',
                  11.5, MUT, 'middle'))
    return wrap(760, 344, e)


def d_async_counter_glitch():
    """异步计数器的进位涟漪：跳变途中会经过错误状态。"""
    e = []
    for y, lab in ((80, 'CLK'), (150, 'Q0'), (220, 'Q1'), (290, 'Q2')):
        e.append(text(40, y, lab, 12, MUT))
    e.append(wire(_square(140, 500, 80, 56, 90, first_hi=True), MUT, 2.0))
    e.append(wire([(140, 160), (188, 160), (188, 126), (268, 126), (268, 160), (348, 160),
                   (348, 126), (428, 126), (428, 160), (500, 160)], ACC, 2.0))
    e.append(wire([(140, 230), (276, 230), (276, 196), (436, 196), (436, 230), (500, 230)],
                  ACC, 2.0))
    e.append(wire([(140, 300), (444, 300), (444, 266), (500, 266)], ACC, 2.0))
    e.append('<rect x="424" y="46" width="28" height="268" rx="4" fill="none" '
             'stroke="%s" stroke-dasharray="4 4"/>' % TEA)
    e.append(text(438, 334, '011 → 010 → 000 → 100', 11, TEA, 'middle'))
    e.append(text(300, 364, '异步计数器每一级都等上一级翻转，延迟逐级累加', 12, MUT, 'middle'))
    e.append(text(300, 386, '所以跳变途中会短暂经过错误状态——直接译码这些输出就会出毛刺',
                  11.5, MUT, 'middle'))
    e.append(text(300, 408, '同步计数器所有触发器共用一个时钟、同时翻转，没有这个问题',
                  11.5, ACC, 'middle'))
    return wrap(640, 420, e)


def d_timing_budget():
    """一个时钟周期的时间预算：余量为负就是建立时间违例。"""
    e = []
    segs = [(130, 70, 'Tcq', ACC, SOFT_A), (200, 230, 'T 组合逻辑', TEA, SOFT_T),
            (430, 60, 'Tsetup', ACC, SOFT_A), (490, 50, 'Tskew', MUT, SURF)]
    for x, w, lab, color, fill in segs:
        e.append(rect(x, 90, w, 40, color, rx=4, fill=fill))
        e.append(text(x + w / 2, 115, lab, 11.5, color, 'middle'))
    e.append('<rect x="540" y="90" width="80" height="40" rx="4" fill="none" '
             'stroke="%s" stroke-dasharray="5 4"/>' % MUT)
    e.append(text(580, 115, '余量', 11.5, MUT, 'middle'))
    e += [line(130, 66, 620, 66, MUT), line(130, 60, 130, 72, MUT), line(620, 60, 620, 72, MUT),
          text(375, 54, 'Tclk = 1 / fmax', 12, CUR, 'middle')]
    e.append(text(375, 172, 'Tclk ≥ Tcq + T组合 + Tsetup + Tskew', 14, ACC, 'middle'))
    e.append(text(375, 204, '想提速只有三条路：缩短组合路径（打拍或简化逻辑）、换更快的器件、压低 skew',
                  12, MUT, 'middle'))
    e.append(text(375, 228, '余量变成负数就是建立时间违例——后果不是变慢，是直接采到错的数据',
                  11.5, MUT, 'middle'))
    e.append(text(375, 252, '保持时间违例则与频率无关，降频也救不了，只能去改路径延迟',
                  11.5, TEA, 'middle'))
    return wrap(700, 264, e)


def d_mealy_vs_moore():
    """同一个输入，Mealy 当拍出结果，Moore 要等下一个时钟沿。"""
    e = []
    for y, lab in ((80, 'CLK'), (150, '输入 x'), (220, 'Mealy 输出'), (290, 'Moore 输出')):
        e.append(text(40, y, lab, 12, MUT))
    e.append(wire(_square(140, 500, 80, 56, 90, first_hi=True), MUT, 2.0))
    e.append(wire([(140, 160), (220, 160), (220, 126), (300, 126), (300, 160), (500, 160)],
                  CUR, 2.0))
    e.append(wire([(140, 230), (206, 230), (206, 196), (212, 196), (212, 230), (220, 230),
                   (220, 196), (300, 196), (300, 230), (500, 230)], TEA, 2.2))
    e.append(wire([(140, 300), (300, 300), (300, 266), (380, 266), (380, 300), (500, 300)],
                  ACC, 2.2))
    e.append(text(209, 188, '毛刺', 10.5, TEA, 'middle'))
    e.append(line(300, 46, 300, 312, MUT, dash='3 4'))
    e += [text(506, 214, '快一拍，但怕毛刺', 11, TEA),
          text(506, 284, '晚一拍，天然干净', 11, ACC)]
    e.append(text(300, 348, '同一个输入，Mealy 当拍就给结果，Moore 要等到下一个时钟沿',
                  12, MUT, 'middle'))
    e.append(text(300, 370, 'Mealy 的输出是组合逻辑，输入上的毛刺会直接传出去；再打一拍就变成 Moore',
                  11.5, MUT, 'middle'))
    return wrap(640, 382, e)


def _tree(root, leaves, foot):
    """题型决策树：一个根问题分出五条入口动作。"""
    e = [rect(280, 56, 200, 40, CUR, fill=SURF),
         text(380, 81, root, 13, CUR, 'middle', weight='600')]
    for i, (title, how) in enumerate(leaves):
        x = 40 + i * 150
        color = ACC if i % 2 == 0 else TEA
        e += arrow(380, 96, x + 67, 126, MUT, size=6)
        e.append(rect(x, 130, 135, 66, color,
                      fill=SOFT_A if color == ACC else SOFT_T))
        e.append(text(x + 67, 156, title, 12, color, 'middle', weight='600'))
        e.append(text(x + 67, 180, how, 11, MUT, 'middle'))
    e.append(text(400, 234, foot, 12, MUT, 'middle'))
    return wrap(820, 246, e)


def d_analog_map_tree():
    return _tree('这道题问什么？', [
        ('导不导通', '假设断开算电位'),
        ('Q 点 / 增益', '先直流后交流'),
        ('反馈类型', '输出短路看反馈'),
        ('运放输出', '先确认有没有负反馈'),
        ('功率 / 效率', '先定输出摆幅'),
    ], '三个合理性检查：VCE 落在 0.3V 与 VCC 之间、增益在几十到几百、效率不超理论上限')


def d_digital_map_tree():
    return _tree('这道题问什么？', [
        ('化简表达式', '卡诺图 + 无关项'),
        ('分析组合电路', '从输出往回写'),
        ('设计组合电路', '真值表 → 卡诺图'),
        ('分析时序电路', '驱动 → 状态方程'),
        ('容量 / 时序', '2ⁿ×m，查 T 公式'),
    ], '组合题的坑在「低电平有效」和漏掉输入组合，时序题的坑在漏画无效状态')


def _gates(items, foot):
    """出口检查：算完之后依次过三道合理性闸门。"""
    e = [rect(30, 76, 110, 52, CUR, fill=SURF),
         text(85, 107, '算完答案', 12, CUR, 'middle')]
    e += arrow(140, 102, 168, 102, MUT, size=6)
    for i, (l1, l2) in enumerate(items):
        x = 170 + i * 200
        color = ACC if i % 2 == 0 else TEA
        e.append(rect(x, 76, 170, 52, color, fill=SOFT_A if color == ACC else SOFT_T))
        e.append(text(x + 85, 98, l1, 11.5, color, 'middle', weight='600'))
        e.append(text(x + 85, 118, l2, 11, MUT, 'middle'))
        e += arrow(x + 170, 102, x + 198, 102, MUT, size=6)
        e += arrow(x + 85, 128, x + 85, 154, MUT, size=6, dash='3 3')
    e.append(rect(770, 76, 90, 52, TEA, fill=SOFT_T))
    e.append(text(815, 107, '可信', 12, TEA, 'middle'))
    e.append('<rect x="170" y="156" width="570" height="34" rx="6" fill="none" '
             'stroke="%s" stroke-dasharray="5 4"/>' % MUT)
    e.append(text(455, 178, '任何一项不过关，就回到对应那一步重算', 11.5, MUT, 'middle'))
    e.append(text(455, 218, foot, 12, MUT, 'middle'))
    return wrap(900, 230, e)


def d_analog_map_checks():
    return _gates([('VCE 落在范围内吗', '0.3 V ~ VCC 之间'),
                   ('增益的量级对吗', '通常几十到几百'),
                   ('效率超上限了吗', '乙类推挽 ≤ 78.5%')],
                  '这三项花不了十秒，却能拦下绝大多数量级错误和符号错误')


def d_digital_map_checks():
    return _gates([('真值表写全了吗', '2ⁿ 行，一行都不能少'),
                   ('有效电平看清了吗', '低电平有效极其常见'),
                   ('无效状态管了吗', '代进方程看能否自启动')],
                  '数电的错大多不在计算，而在漏情况——检查的就是「有没有漏」')


def d_memory_expand():
    """位扩展拼数据宽度，字扩展拼地址深度。"""
    e = []
    panels = [
        (40, ACC, SOFT_A, '位扩展：拼数据宽度', '1K×4', '片 A', '片 B',
         '地址线并联，数据线拼接', '1K × 8'),
        (390, TEA, SOFT_T, '字扩展：拼地址深度', '1K×8', 'CS = 0', 'CS = 1',
         '数据线并联，高位地址做片选', '2K × 8'),
    ]
    for x, color, fill, title, cap, t1, t2, note, res in panels:
        e.append(rect(x, 56, 330, 180, color, fill=fill))
        e.append(text(x + 165, 82, title, 13, color, 'middle', weight='600'))
        for dx, tag in ((30, t1), (190, t2)):
            e.append(rect(x + dx, 104, 110, 66, CUR, fill=SURF))
            e.append(text(x + dx + 55, 132, cap, 12.5, CUR, 'middle'))
            e.append(text(x + dx + 55, 154, tag, 11, MUT, 'middle'))
        e.append(text(x + 165, 194, note, 11.5, MUT, 'middle'))
        e.append(text(x + 165, 220, '→ ' + res, 12.5, color, 'middle'))
    e.append(text(380, 266, '要更宽就并数据线，要更深就加片选——译码器正是用来产生片选的',
                  12, MUT, 'middle'))
    return wrap(760, 278, e)


def d_fsm_three_blocks():
    """三段式状态机：时序、次态、输出各占一个 always 块。"""
    e = []
    blocks = [
        (60, '① 时序逻辑', 'always @(posedge clk)', 'cur ← next', ACC, SOFT_A),
        (300, '② 次态逻辑', 'always @(*)', 'next = f(cur, in)', TEA, SOFT_T),
        (540, '③ 输出逻辑', 'always @(*) 或再打一拍', 'out = g(cur)', ACC, SOFT_A),
    ]
    for x, t, l1, l2, color, fill in blocks:
        e.append(rect(x, 76, 190, 84, color, fill=fill))
        e.append(text(x + 95, 102, t, 12.5, color, 'middle', weight='600'))
        e.append(text(x + 95, 126, l1, 10.5, MUT, 'middle'))
        e.append(text(x + 95, 148, l2, 11, CUR, 'middle'))
    e += arrow(250, 118, 300, 118, MUT, size=6)
    e += arrow(490, 118, 540, 118, MUT, size=6)
    e += [line(395, 160, 395, 192, TEA), line(395, 192, 155, 192, TEA)]
    e += arrow(155, 192, 155, 164, TEA, size=6)
    e.append(text(275, 208, 'next', 11, TEA, 'middle'))
    e += [line(155, 76, 155, 48, ACC), line(155, 48, 635, 48, ACC)]
    e += arrow(635, 48, 635, 72, ACC, size=6)
    e.append(text(395, 40, 'cur', 11, ACC, 'middle'))
    e += arrow(20, 118, 60, 118, MUT, size=6)
    e.append(text(16, 112, 'clk', 11, MUT, 'end'))
    e += arrow(730, 118, 776, 118, TEA, size=6)
    e.append(text(782, 122, 'out', 11, TEA))
    e.append(text(400, 244, '好处是时序和组合严格分开，综合结果可预测、时序也更好收敛',
                  12, MUT, 'middle'))
    e.append(text(400, 266, '最常见的错误是在时序块里塞组合逻辑，或者组合块漏了敏感信号',
                  11.5, MUT, 'middle'))
    return wrap(820, 278, e)


def d_cdc_sync():
    """跨时钟域：单比特用两级同步器，多比特不能这么干。"""
    e = []
    e.append(text(40, 104, '单比特', 12, MUT))
    e.append(rect(120, 76, 90, 48, MUT, fill=SURF))
    e.append(text(165, 104, 'A 域', 12, MUT, 'middle'))
    e += arrow(210, 100, 258, 100, MUT, size=6)
    for x, lab in ((260, 'FF1'), (380, 'FF2')):
        e.append(rect(x, 76, 80, 48, ACC, fill=SOFT_A))
        e.append(text(x + 40, 104, lab, 12, ACC, 'middle'))
    e += arrow(340, 100, 378, 100, MUT, size=6)
    e += arrow(460, 100, 508, 100, TEA, size=6)
    e.append(text(514, 104, 'B 域可安全使用', 11.5, TEA))
    e += [line(300, 124, 300, 146, MUT), line(420, 124, 420, 146, MUT),
          line(300, 146, 420, 146, MUT), text(360, 164, 'clk B', 11, MUT, 'middle')]
    e.append(line(236, 56, 236, 184, MUT, dash='4 4'))
    e.append(text(236, 48, '时钟域边界', 11, MUT, 'middle'))
    e.append(text(360, 196, '两级打拍，把亚稳态传下去的概率压到可忽略', 11.5, MUT, 'middle'))
    e.append(text(360, 234, '但这一招只对单比特有效', 12, ACC, 'middle'))
    e.append(text(360, 258, '多比特信号各位到达时刻不同，会采到一个从未出现过的组合',
                  11.5, MUT, 'middle'))
    e.append(text(360, 280, '所以多比特跨域要用格雷码（每次只变一位），或者走握手 / 异步 FIFO',
                  11.5, MUT, 'middle'))
    return wrap(700, 292, e)


def d_sar_adc():
    """逐次逼近：每比较一次定下一位，n 位只要 n 次。"""
    e = []
    e += arrow(110, 250, 516, 250, MUT, size=6)
    e += arrow(110, 250, 110, 50, MUT, size=6)
    e += [text(522, 255, '比较次数', 11.5, MUT), text(118, 52, '电压', 11.5, MUT)]

    def yv(v):
        return 250 - 180 * v

    e += [line(110, yv(0.667), 500, yv(0.667), TEA, dash='4 4'),
          text(506, yv(0.667) + 4, 'Vin', 11.5, TEA)]
    trials = [(0.5, '1'), (0.75, '0'), (0.625, '1'), (0.6875, '0'), (0.65625, '1')]
    prev = None
    for i, (v, bit) in enumerate(trials):
        x = 150 + i * 70
        y = yv(v)
        if prev is not None:
            e.append(line(x, prev, x, y, MUT, dash='3 3'))
        e.append(line(x, y, x + 60, y, ACC, 2.2))
        e.append(text(x + 30, 272, bit, 12.5, ACC if bit == '1' else MUT, 'middle'))
        prev = y
    e.append(text(106, 272, '定下的位：', 11, MUT, 'end'))
    e.append(text(310, 302, '每比较一次就定下一位，n 位分辨率只要 n 次——这就是逐次逼近',
                  12, MUT, 'middle'))
    e.append(text(310, 324, '转换时间与位数成正比而不是指数，精度高、功耗低，是中速场合的主力',
                  11.5, MUT, 'middle'))
    return wrap(640, 336, e)


def d_decoupling():
    """去耦电容：关键不是容值，是引脚到电容再到地的回路面积。"""
    e = []
    cases = [(40, ACC, SOFT_A, '电容贴着引脚', 240, '回路面积小 → 寄生电感小'),
             (390, MUT, SURF, '电容离得远', 660, '回路面积大 → 高频去耦失效')]
    for x, color, fill, title, cxp, note in cases:
        e.append(rect(x, 56, 330, 180, color, fill=fill))
        e.append(text(x + 165, 82, title, 12.5, color, 'middle', weight='600'))
        ic = x + 50
        e.append(rect(ic, 104, 110, 80, CUR, fill=SURF))
        e.append(text(ic + 55, 148, 'IC', 12.5, CUR, 'middle'))
        e.append(wire([(ic + 110, 120), (cxp, 120), (cxp, 128)], CUR))
        e += cap_v(cxp, 136, color=TEA)
        e.append(wire([(cxp, 145), (cxp, 176), (ic + 110, 176)], CUR))
        e.append('<rect x="%s" y="116" width="%s" height="64" rx="4" fill="none" '
                 'stroke="%s" stroke-dasharray="4 4"/>' % (n(ic + 108), n(cxp - ic - 104), TEA))
        e.append(text(x + 165, 206, note, 11.5, MUT, 'middle'))
    e.append(text(380, 262, '去耦电容的活儿是就近供应瞬态电流，决定成败的不是容值而是回路面积',
                  12, MUT, 'middle'))
    e.append(text(380, 284, '引脚→电容→地这一圈越小越好，所以布线时它必须排在最高优先级',
                  11.5, MUT, 'middle'))
    return wrap(760, 296, e)


def d_probe_loading():
    """探头本身就是电路的一部分：Cp 会把被测波形改掉。"""
    e = []
    e.append(text(40, 114, '被测节点', 11.5, MUT))
    e.append(line(116, 110, 145, 110, CUR))
    e.append(res_h(170, 110, 50, 18, CUR))
    e.append(text(170, 92, 'Rs', 11, CUR, 'middle'))
    e += [line(195, 110, 300, 110, CUR), dot(260, 110)]
    e += [line(260, 110, 260, 128, TEA)]
    e += cap_v(260, 136, color=TEA)
    e += [line(260, 145, 260, 162, TEA)]
    e += gnd(260, 162)
    e.append(text(276, 142, '探头 Cp', 11, TEA))
    e.append(text(306, 114, '示波器', 11.5, MUT))
    boxes = [(60, MUT, SURF, '×1 探头', '1 MΩ // 约 100 pF', '不衰减，但带宽低、负载重'),
             (380, ACC, SOFT_A, '×10 探头', '10 MΩ // 约 15 pF', '衰减 10 倍，带宽高、负载轻')]
    for x, color, fill, title, imp, note in boxes:
        e.append(rect(x, 200, 280, 92, color, fill=fill))
        e.append(text(x + 140, 228, title, 13, color, 'middle', weight='600'))
        e.append(text(x + 140, 254, imp, 11.5, CUR, 'middle'))
        e.append(text(x + 140, 278, note, 11.5, MUT, 'middle'))
    e.append(text(360, 320, '高阻节点、高频信号一律用 ×10——×1 的那 100 pF 足以把波形本身改掉',
                  12, MUT, 'middle'))
    e.append(text(360, 342, '上手前先补偿探头：方波出现过冲或塌陷，就是补偿电容没调好',
                  11.5, MUT, 'middle'))
    return wrap(700, 354, e)


def d_bisect_debug():
    """二分法定位：八级电路量三次就能锁定。"""
    e = []
    for i in range(8):
        x = 60 + i * 90
        e.append(rect(x, 80, 70, 44, ACC if i < 3 else MUT,
                      fill=SOFT_A if i < 3 else SURF))
        e.append(text(x + 35, 108, str(i + 1), 12.5, CUR, 'middle'))
        if i < 7:
            e += arrow(x + 70, 102, x + 90, 102, MUT, size=5)
    e += [text(70, 68, '输入正常', 11, ACC), text(600, 68, '输出不对', 11, MUT)]
    probes = [(420, 152, '① 先量中点', ACC), (240, 192, '② 再量前半的中点', TEA),
              (185, 232, '③ 锁定到这一级', MUT)]
    for x, ytip, lab, color in probes:
        e += arrow(x, 128, x, ytip, color, size=6, dash='3 3')
        e.append(text(x, ytip + 18, lab, 11, color, 'middle'))
    e.append(text(400, 288, '八级电路，二分三次就能定位，比从头到尾一级级量快得多',
                  12, MUT, 'middle'))
    e.append(text(400, 310, '前提是每级之间都有可测的中间点——所以设计时就该留出测试点',
                  11.5, MUT, 'middle'))
    return wrap(800, 322, e)


def d_adder():
    e = []
    e += [rect(250, 70, 140, 120, ACC, rx=6), text(320, 124, 'FA', 20, ACC, 'middle'),
          text(320, 146, '全加器', 11.5, MUT, 'middle')]
    ins = [(100, 'A'), (128, 'B'), (156, 'C_i')]
    for y, lab in ins:
        e += arrow(140, y, 246, y, TEA, size=7)
        e += [text(200, y - 8, lab.replace('_', ''), 12, TEA, 'middle')]
    e += arrow(394, 100, 500, 100, MUT, size=7) + [text(430, 92, 'S 本位和', 12, MUT, 'middle')]
    e += arrow(394, 156, 500, 156, MUT, size=7) + [text(430, 148, 'C_o 进位', 12, MUT, 'middle')]
    e.append(text(320, 226, 'S = A ⊕ B ⊕ Ci', 13, ACC, 'middle'))
    e.append(text(320, 250, 'Co = AB + (A ⊕ B)·Ci', 13, TEA, 'middle'))
    return wrap(640, 270, e)


def d_signals():
    e = []
    e.append(text(80, 40, '模拟信号：连续取值', 12.5, TEA))
    e.append(line(80, 110, 600, 110, MUT, dash='4 4'))
    pts = []
    for i in range(0, 161):
        x = 80 + i * 3.25
        y = 70 - 30 * math.sin(i / 160 * 2.2 * math.pi)
        pts.append((x, y))
    e.append(wire(pts, TEA, 2.2))
    e += [text(70, 74, 'u', 11.5, MUT, 'end'), text(604, 114, 't', 11.5, MUT)]
    e.append(text(80, 170, '数字信号：只有高、低两个电平', 12.5, ACC))
    e.append(line(80, 250, 600, 250, MUT, dash='4 4'))
    e.append(line(80, 250, 80, 195, MUT, dash='4 4'))
    seq = [(80, 250), (140, 250), (140, 195), (230, 195), (230, 250), (320, 250),
           (320, 195), (400, 195), (400, 250), (470, 250), (470, 195), (560, 195), (560, 250)]
    e.append(wire([(80, 250), (80, 250)], ACC))
    e.append('<path d="M%s" stroke="%s" stroke-width="2.2" fill="none"/>'
             % (' L'.join('%s %s' % (n(x), n(y)) for x, y in seq), ACC))
    e += [text(70, 202, '1', 11.5, MUT, 'end'), text(70, 256, '0', 11.5, MUT, 'end'),
          text(604, 254, 't', 11.5, MUT)]
    e.append(text(80, 282, '只关心电平高低，不关心中间值', 12, MUT))
    return wrap(640, 296, e)


def d_steps(labels, colors):
    e = []
    w, gap, x0 = 132, 34, 20
    for i, (lab, col) in enumerate(zip(labels, colors)):
        x = x0 + i * (w + gap)
        e += block(x, 62, w, 58, lab, col)
        if i:
            e += arrow(x - gap + 6, 91, x - 6, 91, CUR, size=7)
    return e


def d_combinational():
    e = d_steps(['逻辑图', '写表达式', '化简', '列真值表'], [ACC, ACC, TEA, TEA])
    e.append(text(20, 162, '从连接关系推到输入与输出的对应关系', 12, MUT))
    return wrap(640, 180, e)


def d_sequential():
    e = d_steps(['驱动方程', '状态方程', '状态表', '状态图'], [ACC, ACC, TEA, TEA])
    e.append(text(20, 162, '把触发器输入写成现态的函数', 12, MUT))
    return wrap(640, 180, e)


def d_counter():
    e = []
    e += arrow(40, 210, 96, 210, CUR, size=7) + [text(40, 200, 'CLK', 12, MUT)]
    boxes = []
    for i in range(4):
        x = 96 + i * 130
        els, p = ff(x, 150, 74, 84, 'FF%d' % i, ACC if i % 2 == 0 else TEA)
        e += els
        boxes.append((x, p))
    e.append(wire([(boxes[0][1]['clk'][0], boxes[0][1]['clk'][1]), (96, 210)]))
    # CLK goes to the first flip-flop only; each Q drives the next clock
    for i in range(3):
        qx, qy = boxes[i][1]['q']
        nx, nclk = boxes[i + 1][1]['clk']
        e.append(wire([(qx, qy), (qx + 20, qy), (qx + 20, nclk), (nx, nclk)], TEA))
        e += [text(qx + 10, qy - 8, 'Q%d' % i, 12, TEA)]
    qx, qy = boxes[3][1]['q']
    e.append(wire([(qx, qy), (qx + 30, qy)], TEA))
    e += [text(qx + 10, qy - 8, 'Q3', 12, TEA)]
    e.append(text(320, 268, '每级二分频，四级共 16 个状态', 12, MUT, 'middle'))
    return wrap(640, 286, e)


def d_decoder():
    e = []
    e += [rect(255, 70, 150, 156, ACC, rx=6),
          text(330, 140, '3-8', 15, ACC, 'middle'),
          text(330, 160, '译码器', 12, ACC, 'middle')]
    for i, y in enumerate((104, 128, 152)):
        e += arrow(150, y, 251, y, TEA, size=7)
        e += [text(196, y - 8, 'A%d' % (2 - i), 12, TEA, 'middle')]
    for i in range(8):
        y = 88 + i * 18
        e += arrow(409, y, 520, y, MUT, size=6)
        e += [text(528, y + 4, 'Y%d' % i, 11, MUT)]
    e.append(text(330, 254, '三位地址选中八条输出线中的一条', 12, MUT, 'middle'))
    return wrap(640, 270, e)


def d_latch():
    e = []
    e += [rect(255, 84, 140, 96, ACC, rx=6),
          text(325, 126, 'SR', 15, ACC, 'middle'),
          text(325, 146, '锁存器', 11.5, MUT, 'middle')]
    e += arrow(140, 110, 251, 110, TEA, size=7) + [text(196, 102, 'S', 12, TEA, 'middle')]
    e += arrow(140, 154, 251, 154, TEA, size=7) + [text(196, 146, 'R', 12, TEA, 'middle')]
    e += arrow(325, 232, 325, 184, MUT, size=7) + [text(340, 214, 'EN', 12, MUT)]
    e += arrow(409, 110, 510, 110, MUT, size=7) + [text(440, 102, 'Q', 12, MUT, 'middle')]
    e += arrow(409, 154, 510, 154, MUT, size=7) + [text(440, 146, 'Q̅', 12, MUT, 'middle')]
    e.append(text(320, 262, 'EN = 1 时按 S、R 置位或复位；EN = 0 时保持原状态', 11.5, MUT, 'middle'))
    return wrap(640, 280, e)


def d_gates():
    e = []
    # --- AND
    e += [text(73, 46, '与门  Y = A·B', 12, ACC, 'middle'),
          line(14, 94, 46, 94, ACC), line(14, 126, 46, 126, ACC),
          text(10, 88, 'A', 11.5, MUT), text(10, 140, 'B', 11.5, MUT)]
    e += and_gate(46, 110, 64, ACC)
    e += arrow(104, 110, 148, 110, ACC, size=6)
    # --- OR
    e += [text(300, 46, '或门  Y = A + B', 12, TEA, 'middle'),
          line(236, 94, 272, 94, TEA), line(236, 126, 272, 126, TEA),
          text(232, 88, 'A', 11.5, MUT), text(232, 140, 'B', 11.5, MUT)]
    e += or_gate(268, 110, 64, TEA, w=68)
    e += arrow(340, 110, 382, 110, TEA, size=6)
    # --- NOT
    e += [text(517, 46, '非门  Y = A̅', 12, CUR, 'middle'),
          line(458, 110, 490, 110, CUR), text(454, 100, 'A', 11.5, MUT)]
    e += not_gate(490, 110, 64, CUR)
    e += arrow(545, 110, 578, 110, CUR, size=6)
    e.append(text(294, 200, '同一逻辑功能可以用不同门实现', 12, MUT, 'middle'))
    return wrap(640, 216, e)


def d_memory():
    e = []
    e += [rect(255, 72, 140, 124, ACC, rx=6),
          text(325, 128, '存储阵列', 12.5, ACC, 'middle'),
          text(325, 150, '2ⁿ × m', 12, MUT, 'middle')]
    for i, y in enumerate((96, 120, 144)):
        e += arrow(120, y, 251, y, TEA, size=7)
    e += [text(120, 82, '地址线 n 根', 11.5, TEA)]
    for i, y in enumerate((96, 120, 144)):
        e += arrow(409, y, 530, y, MUT, size=7)
    e += arrow(325, 236, 325, 200, MUT, size=7) + [text(338, 226, '读写控制', 11.5, MUT)]
    e.append(text(545, 82, '数据线 m 根', 11.5, MUT))
    e.append(text(325, 262, 'n 根地址线给出 2ⁿ 个单元，每个单元 m 位宽', 11.5, MUT, 'middle'))
    return wrap(640, 276, e)


def d_pld():
    e = []
    e += [rect(200, 66, 120, 120, ACC, rx=6), text(260, 132, '与阵列', 12.5, ACC, 'middle')]
    e += [rect(380, 66, 120, 120, TEA, rx=6), text(440, 132, '或阵列', 12.5, TEA, 'middle')]
    for i, y in enumerate((92, 112, 132)):
        e += arrow(110, y, 196, y, TEA, size=7)
    e += [text(110, 78, '输入', 11.5, TEA)]
    for i, y in enumerate((92, 124)):
        e += arrow(320, y, 376, y, ACC, size=7)
    e += arrow(500, 124, 560, 124, MUT, size=7) + [text(566, 129, '输出', 11.5, MUT)]
    e.append(text(320, 224, '与阵列出乘积项，或阵列求和', 12, MUT, 'middle'))
    return wrap(640, 240, e)


def d_register():
    e = []
    for i in range(4):
        x = 70 + i * 132
        els, p = ff(x, 92, 84, 86, 'D FF', ACC)
        e += els
        e += arrow(x - 44, 112, x - 4, 112, TEA, size=6)
        e += [text(x - 44, 100, 'D%d' % i, 11.5, TEA)]
        e += arrow(x + 88, 112, x + 122, 112, MUT, size=6)
        e += [text(x + 92, 98, 'Q%d' % i, 12.5, MUT)]
    e.append(wire([(60, 210), (540, 210)], TEA, dash='4 4'))
    for i in range(4):
        x = 70 + i * 132
        e.append(wire([(x + 6, 210), (x + 6, 154)], TEA))
    e += [text(60, 236, '同一时钟沿更新四位数据', 12, TEA)]
    return wrap(640, 256, e)


def d_timing():
    e = []
    # shaded windows first so the waveforms stay on top
    e.append('<rect x="240" y="52" width="60" height="140" fill="%s" stroke="none"/>' % SOFT_A)
    e.append('<rect x="300" y="52" width="50" height="140" fill="%s" stroke="none"/>' % SOFT_T)
    # clock: low then high, rising edge at x = 300
    e += [text(70, 102, 'CLK', 12, MUT), text(70, 176, 'D', 12, MUT)]
    e.append(wire([(120, 100), (300, 100), (300, 56), (560, 56)], CUR, 2.0))
    e.append(line(300, 56, 300, 236, MUT, dash='4 4'))
    # data: stable, one rising transition that finishes before the setup window
    e.append(wire([(120, 172), (188, 172), (234, 132), (560, 132)], TEA, 2.0))
    e += [text(300, 40, '时钟沿', 11.5, ACC, 'middle')]
    e.append(text(184, 116, '数据变化', 11, MUT, 'end'))
    e += arrow(186, 120, 196, 130, MUT, size=5)
    e += arrow(240, 240, 300, 240, ACC, size=6)
    e += arrow(300, 240, 350, 240, TEA, size=6)
    e += [text(268, 232, 't_su', 11.5, ACC, 'middle'),
          text(327, 232, 't_h', 11.5, TEA, 'middle')]
    e.append(text(120, 286, 't_su 建立时间，t_h 保持时间：这段时间里数据必须已经稳定', 12, MUT))
    return wrap(640, 320, e)


def poly_arrow(pts, color=CUR, size=7, dash=None, w=None):
    els = [wire(pts, color, w, dash)]
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    els.append(head(x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)), color, size))
    return els


def pmos(x, y, color=TEA):
    """P-channel MOSFET drawn as a mirrored n-channel symbol."""
    els, p = nmos(x, y, color)
    return (['<g transform="translate(0,%s) scale(1,-1)">%s</g>' % (n(2 * y), ''.join(els))],
            {'g': p['g'], 'd': (p['d'][0], 2 * y - p['d'][1]), 's': (p['s'][0], 2 * y - p['s'][1])})


def d_diff_amp():
    e = []
    e.append(wire([(221, 88), (441, 88)]))
    e += [line(221, 88, 221, 95), line(441, 88, 441, 95),
          text(451, 93, 'V_CC', 12, MUT)]
    e += [res_v(221, 115, h=40, color=ACC), res_v(441, 115, h=40, color=ACC)]
    e += [text(236, 118, 'R_C', 11.5, ACC), text(456, 118, 'R_C', 11.5, ACC)]
    e1, p1 = npn(200, 165)
    e2, p2 = npn(420, 165)
    e += e1 + e2
    e += arrow(48, 165, 170, 165, TEA, size=7) + [text(52, 154, 'v_i1', 12, TEA)]
    e += arrow(522, 165, 400, 165, TEA, size=7) + [text(468, 154, 'v_i2', 12, TEA)]
    e.append(wire([(221, 196), (221, 222), (441, 222), (441, 196)], CUR))
    e += [dot(221, 196), dot(441, 196), dot(331, 222)]
    e.append('<circle cx="331" cy="243" r="18" stroke="%s" fill="%s"/>' % (TEA, SURF))
    e += arrow(331, 259, 331, 231, TEA, size=7)
    e.append(line(331, 222, 331, 225, CUR))
    e += gnd(331, 261)
    e += [text(354, 248, 'I_EE', 12, TEA), text(246, 120, '', 10, MUT)]
    e.append(text(48, 305, '两管对称，尾电流各分一半；输出取两集电极之差，共模部分抵消', 12, MUT))
    return wrap(600, 320, e)


def d_bode():
    e = []
    e += [wire([(70, 44), (70, 258)], MUT), wire([(70, 258), (560, 258)], MUT)]
    e += [text(62, 48, '|A|', 11.5, MUT, 'end'), text(62, 206, 'φ', 11.5, MUT, 'end'),
          text(566, 263, 'f', 11.5, MUT)]
    e.append(wire([(70, 74), (310, 74), (520, 146)], ACC, 2.4))
    e.append(wire([(70, 208), (310, 208), (520, 248)], TEA, 2.2))
    e.append(line(310, 74, 310, 258, MUT, dash='4 4'))
    e += [dot(310, 74, ACC), text(310, 276, 'f_H', 12, MUT, 'middle')]
    e += [text(76, 60, '中频增益', 11, MUT), text(330, 150, '-20 dB / 十倍频', 11.5, ACC),
          text(516, 244, '-90°', 11, TEA, 'end')]
    e.append(text(70, 306, '过 f_H 后增益按 -20 dB/十倍频 下降，相位同时向 -90° 过渡', 12, MUT))
    return wrap(600, 320, e)


def d_timer555():
    e = []
    e.append(wire([(120, 40), (120, 58)]))
    e += [text(132, 45, 'V_CC', 12, MUT)]
    for y in (76, 116, 156):
        e.append(res_v(120, y, h=32, color=ACC))
        e += [text(102, y + 4, '5k', 10.5, MUT, 'end')]
    e.append(line(120, 172, 120, 186))
    e += gnd(120, 186)
    e.append(wire([(128, 92), (176, 92), (176, 84), (206, 84)], MUT))
    e += [text(170, 76, '2/3 Vcc', 10.5, MUT, 'middle')]
    e.append(wire([(128, 132), (176, 132), (176, 144), (206, 144)], MUT))
    e += [text(170, 156, '1/3 Vcc', 10.5, MUT, 'middle')]
    e += block(210, 64, 116, 40, '上比较器', TEA)
    e += block(210, 124, 116, 40, '下比较器', TEA)
    e += arrow(266, 26, 266, 60, CUR, size=6) + [text(276, 30, 'TH (6)', 11, MUT)]
    e += arrow(266, 204, 266, 168, CUR, size=6) + [text(276, 202, 'TR (2)', 11, MUT)]
    e += block(376, 84, 92, 60, 'RS 触发器', ACC)
    e += arrow(330, 84, 372, 96, CUR, size=6)
    e += arrow(330, 144, 372, 132, CUR, size=6)
    e += block(504, 92, 66, 44, '输出', ACC)
    e += arrow(472, 114, 500, 114, CUR, size=6) + [text(510, 84, 'OUT (3)', 10.5, MUT)]
    e += block(376, 176, 92, 44, '放电管', ACC)
    e += arrow(422, 146, 422, 172, MUT, size=6)
    e += arrow(472, 198, 504, 198, CUR, size=6) + [text(508, 202, 'DIS (7)', 10.5, MUT)]
    e.append(text(120, 268, '三只 5 k 电阻分压出两个阈值，比较器去置位、复位 RS 触发器', 12, MUT))
    return wrap(600, 285, e)


def d_regulator():
    e = []
    e += block(40, 52, 84, 46, '基准', TEA)
    e += block(160, 52, 100, 46, '误差放大', ACC)
    e += block(296, 52, 92, 46, '调整管', ACC)
    e += block(424, 52, 84, 46, 'V_o', TEA)
    e += arrow(128, 75, 156, 75, CUR, size=6)
    e += arrow(264, 75, 292, 75, CUR, size=6)
    e += arrow(392, 75, 420, 75, CUR, size=6)
    e += block(296, 136, 92, 42, '取样', TEA)
    e += [line(466, 98, 466, 157, MUT), arrow(466, 157, 392, 157, MUT, size=6),
          line(342, 136, 342, 118, MUT), arrow(342, 118, 210, 118, MUT, size=6),
          line(210, 118, 210, 102, MUT)]
    e += [text(46, 200, '线性稳压：调整管吃掉全部压差，效率约 Vo/Vin', 12, MUT)]
    e += block(40, 216, 74, 44, 'V_in', TEA)
    e += block(140, 216, 84, 44, '开关管', ACC)
    e += block(252, 216, 66, 44, 'L', ACC)
    e += block(346, 216, 80, 44, 'V_out', TEA)
    e += arrow(118, 238, 136, 238, CUR, size=6)
    e += arrow(228, 238, 248, 238, CUR, size=6)
    e += arrow(322, 238, 342, 238, CUR, size=6)
    e += [dot(232, 238), line(232, 238, 232, 262), diode(232, 274, angle=90, size=20), line(232, 284, 232, 296)]
    e += gnd(232, 296)
    e += cap_v(322, 268, plate=22)
    e += [line(322, 238, 322, 257), line(322, 279, 322, 296)]
    e += gnd(322, 296)
    e += block(112, 306, 96, 40, 'PWM 控制', MUT)
    e += arrow(160, 302, 160, 264, MUT, size=6)
    e += [text(46, 366, '开关稳压：开关管只饱和或截止，靠占空比 D=Vo/Vin 稳压', 12, MUT)]
    return wrap(560, 366, e)


def mos_sym(x, y, pmos=False, color=ACC):
    """Clean MOSFET symbol: vertical gate plate, three channel bars, S/D on the right."""
    c = TEA if pmos else color
    els = [line(x - 22, y, x - 12, y, c),
           line(x - 12, y - 26, x - 12, y + 26, c, 2.6)]
    for a, b in ((-26, -11), (-5, 5), (11, 26)):
        els.append(line(x, y + a, x, y + b, c, 3.0))
    els += [line(x, y - 18, x + 26, y - 18, c), line(x + 26, y - 18, x + 26, y - 38, c),
            line(x, y + 18, x + 26, y + 18, c), line(x + 26, y + 18, x + 26, y + 38, c),
            line(x, y, x + 26, y, c)]
    if pmos:
        els.append(head(x + 26, y, 0, c, 7))
        els += [line(x + 26, y, x + 26, y + 18, c)]
    else:
        els.append(head(x, y, 180, c, 7))
        els += [line(x + 26, y, x + 26, y + 18, c)]
    return els, {'g': (x - 22, y), 'top': (x + 26, y - 38), 'bot': (x + 26, y + 38)}


def d_cmos():
    e = []
    e.append(wire([(240, 42), (320, 42)]))
    e += [text(326, 47, 'V_DD', 12, MUT)]
    pe, pp = mos_sym(200, 90, pmos=True, color=ACC)
    ne, np_ = mos_sym(200, 172, pmos=False, color=TEA)
    e += pe + ne
    e += [text(234, 62, 'PMOS', 11.5, ACC), text(234, 210, 'NMOS', 11.5, TEA)]
    e.append(wire([(226, 52), (226, 42), (240, 42)], CUR))
    e.append(wire([(226, 128), (226, 210)], CUR))
    e += [dot(226, 142), wire([(226, 142), (296, 142)])]
    e += [text(302, 147, 'V_out', 11.5, MUT)]
    e += gnd(226, 210)
    e.append(wire([(178, 90), (178, 172)], CUR))
    e += [dot(178, 142), arrow(104, 142, 174, 142, CUR, size=6),
          text(108, 130, 'V_in', 11.5, MUT)]
    # TTL push-pull stage
    e.append(wire([(452, 46), (520, 46)]))
    e += [text(526, 51, 'V_CC', 11.5, MUT), line(486, 46, 486, 54)]
    e += block(448, 54, 76, 40, '上管', ACC)
    e += block(448, 154, 76, 40, '下管', ACC)
    e += [wire([(486, 94), (486, 154)]), dot(486, 128)]
    e += arrow(486, 128, 546, 128, MUT, size=6) + [text(552, 133, '输出', 11.5, MUT)]
    e += gnd(486, 194)
    e += block(348, 108, 72, 40, '倒相', TEA)
    e += arrow(420, 128, 482, 128, CUR, size=6)
    e += [text(348, 92, 'TTL 推拉输出', 11.5, MUT)]
    e.append(text(56, 262, 'CMOS 靠互补对省电，TTL 靠推拉输出带载；两者输入悬空行为相反', 12, MUT))
    return wrap(610, 280, e)


def d_fsm():
    e = []
    states = [('S0', 80, 108), ('S1', 208, 108), ('S2', 336, 108), ('S3', 456, 108)]
    r = 30
    for lab, x, y in states:
        e.append('<circle cx="%s" cy="%s" r="%s" stroke="%s" fill="%s"/>' % (n(x), n(y), r, ACC, SURF))
        e.append(text(x, y + 5, lab, 13, ACC, 'middle'))
    e += poly_arrow([(112, 108), (174, 108)], MUT, 7) + [text(143, 100, '1', 11.5, MUT, 'middle')]
    e += poly_arrow([(240, 108), (302, 108)], MUT, 7) + [text(271, 100, '1', 11.5, MUT, 'middle')]
    e += poly_arrow([(368, 108), (422, 108)], MUT, 7) + [text(395, 100, '0', 11.5, MUT, 'middle')]
    e.append('<path d="M318 80 A 16 16 0 1 1 350 80" stroke="%s" fill="none"/>' % MUT)
    e += [head(350, 80, -70, MUT, 6), text(356, 74, '1', 11.5, MUT)]
    e += poly_arrow([(456, 78), (456, 32), (208, 32), (208, 74)], TEA, 7)
    e += [text(330, 24, '1 / y = 1', 11.5, TEA, 'middle')]
    e += poly_arrow([(208, 138), (208, 178), (80, 178), (80, 142)], TEA, 7)
    e += [text(144, 194, '0', 11.5, TEA, 'middle')]
    e += poly_arrow([(456, 138), (456, 216), (80, 216), (80, 142)], MUT, 7)
    e += [text(268, 232, '0', 11.5, MUT, 'middle')]
    e.append(text(80, 268, '四个状态记住已收到 110 的哪一段；命中后回 S1 以支持重叠检测', 12, MUT))
    return wrap(600, 285, e)


def d_system():
    e = []
    e += block(40, 60, 88, 50, '输入输出', TEA)
    e += block(172, 60, 100, 50, '控制器', ACC)
    e += block(316, 60, 110, 50, '数据通路', ACC)
    e += block(316, 156, 110, 46, '存储器', TEA)
    e += block(172, 156, 100, 46, '时钟与复位', MUT)
    e += arrow(132, 78, 168, 78, CUR, size=6)
    e += arrow(168, 94, 132, 94, CUR, size=6)
    e += arrow(276, 85, 312, 85, CUR, size=6) + [text(292, 76, '使能', 10.5, MUT)]
    e += arrow(371, 114, 371, 152, CUR, size=6)
    e += arrow(357, 152, 357, 114, CUR, size=6)
    e += [text(380, 140, '数据', 10.5, MUT)]
    e += arrow(240, 152, 240, 114, MUT, size=6) + [text(248, 140, 'clk/rst', 10.5, MUT)]
    e.append(wire([(84, 244), (470, 244)], TEA, dash='5 4'))
    for x in (84, 222, 371):
        e.append(line(x, 244, x, 202 if x != 84 else 236, TEA, None, '4 4'))
    e += [line(84, 244, 84, 112, TEA), dot(84, 244), dot(371, 244), dot(222, 244)]
    e += [text(76, 260, '总线', 11, TEA)]
    e.append(text(40, 292, '控制器给使能，数据通路干活，存储放中间结果，全部听同一个时钟', 12, MUT))
    return wrap(600, 306, e)


def d_adc():
    e = []
    pts = []
    for i in range(0, 121):
        x = 80 + i * 2.0
        y = 78 - 26 * math.sin(i / 120 * 2.4 * math.pi)
        pts.append((x, y))
    e.append(wire(pts, TEA, 2.0))
    e.append(line(80, 78, 320, 78, MUT, dash='3 3'))
    for i in range(0, 121, 12):
        x, y = pts[i]
        e.append(dot(x, y, ACC, 2.6))
    e += [text(80, 40, '模拟输入与采样点', 11.5, MUT), text(330, 78, 't', 11, MUT)]
    e += [text(80, 132, '每个采样点被量化到最近的刻度，误差不超过半格', 12, MUT)]
    # R-2R ladder
    e.append(wire([(112, 178), (400, 178)], MUT))
    e += [text(104, 172, 'V_REF', 11, MUT, 'end')]
    nodes = [140, 220, 300, 380]
    for i, x in enumerate(nodes):
        e.append(wire([(x, 178), (x, 188)], CUR))
        e.append(line(x - 8, 188, x + 8, 188, CUR, 2.4))
        e.append(line(x - 5, 196, x + 5, 196, CUR, 2.4))
        e.append(wire([(x, 196), (x, 206)], CUR))
        e += [text(x, 172 - 14, 'd%d' % (3 - i), 10.5, MUT, 'middle')]
    for i, x in enumerate(nodes[:-1]):
        mid = (nodes[i] + nodes[i + 1]) / 2
        e.append(res_h(mid, 214, w=38, h=13, color=ACC))
        e.append(wire([(x, 206), (x, 214), (mid - 19, 214)], CUR))
        e.append(wire([(mid + 19, 214), (nodes[i + 1], 214), (nodes[i + 1], 206)], CUR))
    for x in nodes:
        e.append(res_v(x, 240, h=30, color=TEA))
        e.append(wire([(x, 255), (x, 268)], CUR))
    e.append(wire([(130, 268), (390, 268)], CUR))
    e += [dot(130, 268), dot(390, 268)]
    e += gnd(260, 268)
    els, op = opamp(430, 238, w=70, h=70, color=ACC)
    e += els
    e.append(wire([(380, 214), (400, 214), (400, 221), (428, 221)], CUR))
    e.append(wire([(430, 256), (410, 256), (410, 268)], CUR))
    e += [dot(410, 268), wire([(500, 238), (546, 238)]), text(552, 243, 'V_o', 11.5, MUT)]
    e += [text(112, 300, 'R-2R 梯形网络只用 R 与 2R 两种阻值，每节电流减半即二进制权重', 12, MUT)]
    return wrap(600, 300, e)


def d_build():
    e = []
    labels = ['原理图', '布局布线', '打样', '焊接', '上电检查']
    subs = ['网表与封装', '走线与铺地', 'PCB 或洞洞板', '去耦与极性', '通断与电压']
    cols = [ACC, ACC, TEA, TEA, MUT]
    w, gap, x0 = 96, 14, 18
    for i, (lab, sub, col) in enumerate(zip(labels, subs, cols)):
        x = x0 + i * (w + gap)
        e += block(x, 70, w, 58, lab, col, sub=sub, size=11.5)
        if i:
            e += arrow(x - gap + 2, 99, x - 4, 99, CUR, size=6)
    e.append(text(18, 168, '每一步都要有可检查的输出，否则错误会一路带到最后', 12, MUT))
    return wrap(600, 186, e)


def d_lab():
    e = []
    e += block(50, 92, 110, 66, '被测电路', TEA)
    e += [dot(160, 112), wire([(160, 112), (300, 112)])]
    e += [text(196, 104, '探头 10×', 11, ACC)]
    e.append(rect(300, 62, 176, 132, ACC, rx=8))
    wv = []
    for i in range(0, 61):
        x = 318 + i * 2.3
        y = 128 - 26 * math.sin(i / 60 * 2 * math.pi)
        wv.append((x, y))
    e.append(wire(wv, ACC, 2.0))
    e += [text(312, 84, 'CH1', 11, ACC), text(392, 186, '示波器', 11, MUT, 'middle')]
    e += [dot(160, 140), line(160, 140, 160, 214, TEA, None, '4 4')]
    e += [wire([(160, 214), (300, 214)], TEA, None, '4 4'), text(196, 206, '地夹', 11, TEA)]
    e += gnd(300, 214)
    e.append(text(50, 254, '地夹只能接电路的地；测高侧信号要用差分探头', 12, MUT))
    return wrap(600, 272, e)


def d_debug():
    e = []
    rows = [('一级 电源', 'V_CC 到位？'), ('二级 静态', 'Q 点在放大区？'),
            ('三级 动态', '逐级波形对吗？'), ('四级 负载', '接载后还正常？')]
    cols = [ACC, ACC, TEA, TEA]
    for i, ((lab, ask), col) in enumerate(zip(rows, cols)):
        y = 50 + i * 62
        e += block(150, y, 150, 46, lab, col, size=11.5)
        e += [text(140, y + 28, ask, 11, MUT, 'end')]
        if i:
            e += arrow(225, y - 16, 225, y - 2, CUR, size=6)
        e += arrow(302, y + 23, 360, y + 23, MUT, size=5, dash='4 3')
    e += [line(368, 50, 368, 268, MUT, None, '4 3'), text(376, 44, '不通过就停在此级定位', 11, MUT)]
    e.append(text(60, 306, '顺序不能颠倒：电源不对，后面所有测量都没有意义', 12, MUT))
    return wrap(600, 320, e)


DIAGRAMS = {
    'analog/amp-small.md': [d_amp_small, d_three_configs],
    'analog/bjt-bias.md': [d_bjt_loadline, d_bjt_bias],
    'analog/bjt.md': [d_bjt, d_bjt_output],
    'analog/bridge.md': [d_signal_chain, d_three_passes],
    'analog/diode-circuit.md': [d_diode_circuit, d_rectify_wave],
    'analog/feedback.md': [d_feedback, d_feedback_topologies],
    'analog/fet.md': [d_fet, d_fet_regions],
    'analog/filter.md': [d_filter, d_filter_responses],
    'analog/opamp-circuit.md': [d_opamp_circuit, d_integrator_wave],
    'analog/opamp.md': [d_opamp, d_opamp_limits],
    'analog/oscillator.md': [d_oscillator, d_osc_startup],
    'analog/power.md': [d_power, d_thermal_chain],
    'analog/semiconductor.md': [d_semiconductor, d_diode_iv],
    'digital/adder.md': [d_adder, d_carry_delay],
    'digital/bridge.md': [d_signals, d_quantize],
    'digital/combinational.md': [d_combinational, d_hazard_wave],
    'digital/counter.md': [d_counter, d_async_counter_glitch],
    'digital/encoder.md': [d_decoder, d_mux],
    'digital/latch.md': [d_latch, d_latch_vs_ff],
    'digital/logic-gate.md': [d_gates, d_nand_universal],
    'digital/memory.md': [d_memory, d_memory_expand],
    'digital/pld.md': [d_pld, d_fsm_three_blocks],
    'digital/register.md': [d_register, d_shift_register],
    'analog/diff-amp.md': [d_diff_amp, d_diff_cm_dm],
    'analog/freq-response.md': [d_bode, d_cascade_bw],
    'analog/timer.md': [d_timer555, d_555_astable],
    'analog/regulator.md': [d_regulator, d_buck_wave],
    'digital/gate-internal.md': [d_cmos, d_logic_levels],
    'digital/fsm.md': [d_fsm, d_mealy_vs_moore],
    'digital/system.md': [d_system, d_cdc_sync],
    'mixed/adc-dac.md': [d_adc, d_sar_adc],
    'mixed/build.md': [d_build, d_decoupling],
    'mixed/lab.md': [d_lab, d_probe_loading],
    'mixed/debug.md': [d_debug, d_bisect_debug],
    'analog/map.md': [d_analog_map_tree, d_analog_map_checks],
    'digital/map.md': [d_digital_map_tree, d_digital_map_checks],
    'digital/sequential.md': [d_sequential, d_state_encoding],
    'digital/timing.md': [d_timing, d_timing_budget],
    'digital/number.md': [d_number_bases, d_twos_complement_ring],
}


def rewrite(check_only=False):
    changed = 0
    for rel, builders in DIAGRAMS.items():
        path = DOCS / rel
        text_ = path.read_text(encoding='utf-8')
        blocks = list(re.finditer(r'```svg\n([\s\S]*?)```', text_))
        if len(blocks) != len(builders):
            raise SystemExit('%s: %d blocks, expected %d' % (rel, len(blocks), len(builders)))
        out, pos = [], 0
        for m, build in zip(blocks, builders):
            cap = ''
            head = m.group(1).strip().splitlines()
            if head and head[0].startswith('caption:'):
                cap = head[0]
            out.append(text_[pos:m.start()])
            body = (cap + '\n' if cap else '') + build()
            out.append('```svg\n' + body.rstrip() + '\n```')
            pos = m.end()
        out.append(text_[pos:])
        new = ''.join(out)
        if new != text_:
            changed += 1
            if not check_only:
                path.write_text(new, encoding='utf-8')
    print('diagrams rewritten: %d' % changed)


if __name__ == '__main__':
    rewrite()
