"""Shared by the pictures of Chapter 10 of S1: a sheep, a jumper, yarn, trees, a cotton bush, fires in works, and the people who work there.

The workers have fixed clothes too, so that a child sees: another person does the next step. Each one wears the gear of the work, and no child
stands near a fire, a machine or a tool."""

import json
import math
import random

import numpy as np
from _s1 import CM, FLOOR, INK, MATERIALS, PEOPLE, TABLE, WATER, WATER_EDGE, Art, box, dense, ground, inside, oval, spline, strip, thing, tube

from chb.figlib import FULL, MAIN

# workers: skin, hair, top, legs, shoes, and the thing on the head
WORKERS = {
    "shearer": (dict(skin="#EFC49A", hair="#8A4B22", top="#7A9A4E", legs="#5B6472", shoe="#4A3B30", s=1.0), "cap"),
    "washer": (dict(skin="#8D5B3E", hair="#23202A", top="#F2B84B", legs="#3D66A8", shoe="#2F7F6B", s=1.0), "scarf"),
    "spinner": (dict(skin="#F4CFA6", hair="#23202A", top="#8E6BBF", legs="#5B6472", shoe="#4A3B30", s=1.0), "scarf"),
    "forester": (dict(skin="#B97D54", hair="#3A241A", top="#F08A24", legs="#4F6B45", shoe="#4A3B30", s=1.0), "helmet"),
    "maker": (dict(skin="#F4CFA6", hair="#8A4B22", top="#2F9C95", legs="#5B6472", shoe="#4A3B30", s=1.0), "cap"),
    "smelter": (dict(skin="#EFC49A", hair="#3A241A", top="#9AA3AF", legs="#6B7480", shoe="#4A3B30", s=1.0), "shield"),
}
for _name, (_look, _hat) in WORKERS.items():
    PEOPLE.setdefault(_name, _look)
WOOL, WOOL_LINE = "#FFFDF6", "#8A8375"
YARN, YARN_LINE = "#E4483C", "#8E241C"
LEAF, LEAF_LINE, BARK, BARK_LINE = "#5FAF62", "#2F6B38", "#A9784C", "#6B4423"
EARTH, GRASS = "#C99F6B", "#8CC27A"
FIRE = ("#F2542D", "#FF9A2E", "#FFE27A")


def four(c, height):
    """Four pictures with numbers in two rows. Gives the box of each."""
    h = height / 2
    return [*strip(c, 2, FULL, h, y0=CM * h), *strip(c, 2, FULL, h, first=3)]


def floor(c, b, y, under=FLOOR):
    """The floor of one picture of a strip, y centimetres above its foot, and its edge again."""
    ground(c, *b, floor=b[1] + y, wall=None, under=under)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)


def tabletop(c, b):
    """One picture of a strip as a table seen from above. The number of the picture keeps its dark dot."""
    a = Art(c)
    a.shape(box(*b, 0.3), TABLE, None)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    a.dot((b[0] + 0.5, b[3] - 0.5), 0.36, INK)


def cards(c, height, names, per=4):
    """White cards with a letter or a number in the corner, `per` in a row. Gives the place of the thing on each."""
    rows = -(-len(names) // per)
    w, h = (CM * FULL - 0.1 - 0.25 * (per - 1)) / per, (CM * height - 0.1 - 0.25 * (rows - 1)) / rows
    a, out = Art(c), []
    for k, name in enumerate(names):
        x, y = 0.05 + k % per * (w + 0.25), 0.05 + (rows - 1 - k // per) * (h + 0.25)
        a.shape(box(x, y, x + w, y + h, 0.25), "#FFFFFF", "#C9B99C", 1.2)
        c.text((x + 0.42, y + h - 0.45), rf"\textbf{{{name}}}", size="LARGE", color=INK)
        out.append(Art(c, (x + w / 2, y + 0.55), min((h - 1.35) / 2.4, w / 3.1)))
    return out


def table_card(c, p, w, h, what):
    """A small card with the picture of cotton, a sheep or a pump, with its middle at p."""
    a = Art(c)
    a.shape(box(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.08), "#FFFFFF", INK, 1.2)
    s = min((w - 0.16) / 3.0, (h - 0.2) / 2.5)
    cardpic(Art(c, (p[0], p[1] - 1.2 * s), s), what)


def sandheap(a, w=1.5, seed=6):
    """A heap of pale sand, 2 w units wide, on the line y = 0."""
    p = spline([(-w, 0.0), (-0.55 * w, 0.32 * w), (-0.1 * w, 0.6 * w), (0.12 * w, 0.6 * w), (0.55 * w, 0.3 * w), (w, 0.0), (0, -0.06 * w)])
    a.shape(p, "#EBD9A8", "#8A6D3A", 1.3)
    rng = random.Random(seed)
    q = [(rng.uniform(-w, w), rng.uniform(0.03, 0.56 * w)) for _ in range(150)]
    for u, ok in zip(q, inside(p, q), strict=True):
        if ok:
            a.dot(u, 0.025, "#B08A4A")


def hat(a, who):
    """What a worker wears on the head. `a` is the place that person() gave back."""
    kind = WORKERS[who][1]
    if kind == "cap":
        a.shape(spline([(-1.0, 5.55), (-0.8, 6.15), (0, 6.4), (0.8, 6.15), (1.0, 5.55), (0, 5.68)]), "#5B8FCB")
        a.shape(tube([(0.2, 5.62), (1.45, 5.5)], 0.24), "#3D66A8")
    elif kind == "scarf":
        a.shape(spline([(-1.12, 4.95), (-1.12, 5.7), (-0.7, 6.2), (0, 6.38), (0.7, 6.2), (1.12, 5.7), (1.12, 4.95), (0.85, 5.55), (0, 5.72), (-0.85, 5.55)]), "#F4A9A0", "#A5463C")
        for x, y in ((-0.6, 5.95), (0, 6.08), (0.6, 5.95), (-0.95, 5.55), (0.95, 5.55)):
            a.dot((x, y), 0.08, "#FFFFFF")
    elif kind == "helmet":
        a.shape(spline([(-1.05, 5.5), (-0.85, 6.15), (0, 6.5), (0.85, 6.15), (1.05, 5.5), (0, 5.62)]), "#FFD23F")
        a.shape(tube([(-1.25, 5.52), (0, 5.62), (1.25, 5.52)], 0.2), "#F0B400")
    elif kind == "shield":                                  # a hood, and a clear shield before the face
        a.shape(spline([(-1.15, 4.6), (-1.2, 5.6), (-0.75, 6.25), (0, 6.45), (0.75, 6.25), (1.2, 5.6), (1.15, 4.6), (0.92, 5.4), (0, 5.72), (-0.92, 5.4)]), "#C8CED6", "#46505C")
        a.shape(box(-0.95, 4.35, 0.95, 5.62, 0.2), "#BFE6F7", "#46505C", 1.2, opacity=0.45)


def sheep(a, shorn=0.0, face=1, grass=False):
    """A sheep, 3 units wide and 2.2 high, on the line y = 0. `shorn` is the part of its back without wool."""
    b = a if face == 1 else a.sub(flip=True)
    for x in (-0.85, -0.45, 0.45, 0.8):
        b.shape(tube([(x, 0.95), (x, 0.08)], 0.2), "#4B4650", INK, 1.0)
    n = 15
    q = [(1.12 * math.cos(t), 1.32 + 0.66 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    thin = spline([(-0.98, 1.3), (-0.75, 1.68), (0, 1.76), (0.8, 1.72), (1.02, 1.35), (0.75, 0.92), (0, 0.84), (-0.75, 0.9)])
    if shorn < 1:
        for x, y in q:
            if x > -1.2 + 2.4 * shorn:
                b.dot((x, y), 0.3, WOOL, WOOL_LINE, 1.2)
    b.shape(thin, "#F3DCCB", WOOL_LINE, 1.2)
    if shorn < 1:
        x0 = -1.2 + 2.4 * shorn
        p = np.array([(max(x, x0), y) for x, y in oval((0, 1.32), 1.18, 0.72, n=60)])
        b.shape(p, WOOL, None)
        for k, (x, y) in enumerate((i, j) for i in np.arange(-0.85, 0.95, 0.42) for j in (1.0, 1.35, 1.68)):
            if x - 0.12 > x0:
                y += 0.12 * (k // 3 % 2)
                b.stroke([(x - 0.12, y), (x - 0.02, y - 0.1), (x + 0.1, y - 0.02), (x + 0.04, y + 0.08)], WOOL_LINE, 1.0)
        if shorn:
            b.stroke([(x0, 0.8), (x0 + 0.06, 1.1), (x0 - 0.05, 1.4), (x0 + 0.05, 1.9)], WOOL_LINE, 1.2)
    b.shape(spline([(1.0, 2.0), (1.35, 2.12), (1.72, 1.75), (1.78, 1.4), (1.55, 1.25), (1.2, 1.42), (1.0, 1.7)]), "#4B4650", INK, 1.1)
    b.shape(spline([(1.1, 1.95), (0.8, 1.98), (0.72, 1.8), (1.0, 1.75)]), "#4B4650", INK, 1.0)
    for x, y in ((1.05, 2.08), (1.22, 2.2), (0.95, 2.22)):
        if shorn < 1:
            b.dot((x, y), 0.17, WOOL, WOOL_LINE, 1.0)
    b.dot((1.42, 1.82), 0.09, "#FFFFFF")
    b.dot((1.44, 1.81), 0.045, INK)
    if grass:
        for x in np.arange(-1.9, 2.1, 0.45):
            b.stroke([(x, 0.0), (x + 0.05, 0.22)], LEAF_LINE, 1.2, soft=False)


def fleece(a, w=1.0, seed=2):
    """A heap of loose wool, 2 w units wide, on the line y = 0."""
    rng = random.Random(seed)
    pts = [(w * x, y) for y, row in ((0.25, (-0.75, -0.38, 0, 0.38, 0.75)), (0.62, (-0.5, -0.15, 0.2, 0.55)), (0.95, (-0.2, 0.18))) for x in row]
    for x, y in pts:
        a.dot((x, y * w), 0.31 * w, WOOL, WOOL_LINE, 1.1)
    a.shape(oval((0, 0.42 * w), 0.72 * w, 0.36 * w), WOOL, None)
    for x, y in pts:
        s = rng.uniform(0.8, 1.2) * 0.13 * w
        a.stroke([(x - s, y * w), (x, y * w - 0.7 * s), (x + s, y * w), (x + 0.3 * s, y * w + 0.8 * s)], WOOL_LINE, 1.0)


def yarn(a, r=0.8, tail=None, fill=YARN, line=YARN_LINE):
    """A ball of yarn on the line y = 0. `tail` is a line of loose yarn from its foot."""
    if tail:
        a.stroke(tail, line, 4.0)
        a.stroke(tail, fill, 2.6)
    ball = oval((0, r), r, r, n=60)
    a.shape(ball, fill, None)
    for turn, k in ((25, 5), (95, 4), (155, 4)):
        co, si = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        for i in range(-k, k + 1):
            t = i * r / (k + 0.6)
            if turn != 25 and i < 0:
                continue
            half = math.sqrt(max(r * r - t * t, 0)) * 0.96
            q = [(s * half, t + 0.12 * r * math.cos(s * math.pi / 2)) for s in np.linspace(-1, 1, 13)]
            q = np.array([(x * co - y * si, r + x * si + y * co) for x, y in q])
            q = q[np.hypot(q[:, 0], q[:, 1] - r) < 0.97 * r]
            if len(q) > 2:
                a.stroke(q, line, 1.0, soft=False)
    a.shape(ball, "none", line, 1.3)


JUMPER = [(-0.62, 0.1), (0.62, 0.1), (0.62, 1.35), (0.92, 0.35), (1.3, 0.45), (1.05, 1.75), (0.6, 2.18), (0.3, 2.26), (0, 2.14), (-0.3, 2.26), (-0.6, 2.18), (-1.05, 1.75), (-1.3, 0.45), (-0.92, 0.35), (-0.62, 1.35)]


def jumper(a, part=1.0, seed=1):
    """A red knitted jumper, 2.6 units wide and 2.3 high. `part` below 1 gives only its lower part, as on the needles."""
    p = dense(JUMPER, 0.12)
    if part < 1:
        y = 0.1 + 2.1 * part
        p = dense([(-0.62, 0.1), (0.62, 0.1), (0.62, y), (-0.62, y)], 0.1)
    a.shape(p, YARN, None)
    u = 0.2 / a.size
    n = int(2.6 / u) + 2
    for i in range(-n, n + 1):
        for j in range(-1, 2 * n):
            x, y = i * u, j * u
            v = np.array([(x - 0.36 * u, y + 0.3 * u), (x, y - 0.3 * u), (x + 0.36 * u, y + 0.3 * u)])
            if inside(p, v).all():
                a.stroke(v, "#F7A59D", 1.0, soft=False)
    a.shape(p, "none", YARN_LINE, 1.4)
    for x0, x1, y in ((-0.6, 0.6, 0.28),):
        a.stroke([(x0, y), (x1, y)], YARN_LINE, 1.0, soft=False)
    if part == 1:
        for s in (-1, 1):
            a.stroke([(0.89 * s, 0.52), (1.27 * s, 0.62)], YARN_LINE, 1.0, soft=False)
        a.stroke([(-0.3, 2.12), (0, 1.98), (0.3, 2.12)], YARN_LINE, 1.2)


def tree(a, h=4.0, w=1.35, seed=3, trunk=0.42):
    """A tree with a round crown on the line y = 0."""
    a.shape(np.array([(-0.75 * trunk, 0), (0.75 * trunk, 0), (0.45 * trunk, 0.6 * h), (-0.45 * trunk, 0.6 * h)]), BARK, BARK_LINE, 1.3)
    for x in (-0.18, 0.12):
        a.stroke([(x * trunk * 2, 0.12), (x * trunk * 1.6, 0.35 * h)], BARK_LINE, 0.8)
    m = 0.72 * h
    for k in range(9):
        t = 2 * math.pi * k / 9
        a.dot((0.68 * w * math.cos(t), m + 0.5 * w * math.sin(t)), 0.46 * w, LEAF, LEAF_LINE, 1.2)
    a.shape(oval((0, m), 0.85 * w, 0.68 * w), LEAF, None)
    rng = random.Random(seed)
    for _ in range(9):
        x, y = rng.uniform(-0.8, 0.8) * w, m + rng.uniform(-0.55, 0.6) * w
        a.stroke([(x - 0.12 * w, y), (x, y - 0.09 * w), (x + 0.12 * w, y)], LEAF_LINE, 1.0)


def log(a, w=1.6, r=0.3):
    """A log that lies, with its cut end on the right."""
    a.shape(box(-w, 0, w, 2 * r, 0.1), BARK, BARK_LINE, 1.2)
    for y in (0.45 * r, 1.0 * r, 1.5 * r):
        a.stroke([(-0.9 * w, y), (0.75 * w, y)], BARK_LINE, 0.8, soft=False)
    a.shape(oval((w, r), 0.55 * r, r), "#EBC796", BARK_LINE, 1.2)
    a.shape(oval((w, r), 0.28 * r, 0.52 * r), "none", "#B57F45", 1.0)


def chips(a, w=1.2, seed=4):
    """A heap of small flat pieces of wood."""
    rng = random.Random(seed)
    put = [(x, y) for y in np.arange(0.08, 0.72 * w, 0.17) for x in np.arange(-w, w, 0.27) if abs(x) < w - 1.3 * y]
    for x, y in sorted(put, key=lambda p: -p[1]):
        t = rng.uniform(-40, 40)
        b = a.sub((x + rng.uniform(-0.06, 0.06), y + rng.uniform(-0.04, 0.04)), 1.0, turn=t)
        b.shape([(-0.2, -0.09), (0.17, -0.1), (0.21, 0.08), (-0.16, 0.1)], rng.choice(("#EBC796", "#DDAE74", "#F3DAB4")), "#7A4B22", 0.9)


def vat(a, w=1.5, h=0.95, inside_fill="#F4F0E2", line="#46505C", wall="#9FB4CC"):
    """A large vat with something wet in it, on the line y = 0."""
    a.shape(np.array([*[(w * math.cos(t), 0.14 + 0.16 * w * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 20)], (w, h), (-w, h)]), wall, line, 1.3)
    a.shape(oval((0, h), w, 0.2 * w, n=60), "#DCE5F0", line, 1.3)
    a.shape(oval((0, h - 0.02), 0.9 * w, 0.15 * w, n=60), inside_fill, "#A79F88", 0.9)


def fire(a, w=0.5, h=0.9):
    """A fire. It is drawn only in a closed work, with trained people."""
    for k, col in zip((1.0, 0.68, 0.36), FIRE, strict=True):
        a.shape(spline([(-w * k, 0.05), (-0.8 * w * k, 0.45 * h * k), (-0.45 * w * k, 0.3 * h * k), (-0.15 * w * k, h * k), (0.2 * w * k, 0.5 * h * k), (0.5 * w * k, 0.78 * h * k), (0.95 * w * k, 0.3 * h * k), (w * k, 0.05), (0, 0)]), col, "#9C2A12" if k == 1 else None, 1.1)


def furnace(a, brick="#C9694A", line="#6E2E1C"):
    """A great furnace of bricks with a mouth that glows: 3 units wide and 3 high."""
    a.shape(np.array([(-1.5, 0), (1.5, 0), (1.35, 2.5), (0.5, 3.0), (-0.5, 3.0), (-1.35, 2.5)]), brick, line, 1.4)
    for j, y in enumerate(np.arange(0.3, 2.5, 0.32)):
        a.stroke([(-1.47 + 0.05 * y, y), (1.47 - 0.05 * y, y)], "#E9A58C", 0.9, soft=False)
        for x in np.arange(-1.2 + 0.25 * (j % 2), 1.25, 0.5):
            a.stroke([(x, y), (x, min(y + 0.32, 2.5))], "#E9A58C", 0.9, soft=False)
    a.shape(np.array([(-0.75, 0.45), (0.75, 0.45), *[(0.75 * math.cos(t), 1.25 + 0.55 * math.sin(t)) for t in np.linspace(0, math.pi, 20)]]), "#7A1F10", line, 1.4)
    fire(a.sub((0, 0.47)), 0.62, 1.15)


def clay(a, w=1.0):
    """A lump of wet clay on the line y = 0."""
    a.shape(spline([(-w, 0.05), (-0.95 * w, 0.5 * w), (-0.45 * w, 0.88 * w), (0.1 * w, 0.8 * w), (0.6 * w, 0.98 * w), (w, 0.5 * w), (0.98 * w, 0.05), (0, 0)]), "#B9765A", "#6E3F2B", 1.4)
    a.stroke([(-0.55 * w, 0.55 * w), (-0.3 * w, 0.68 * w), (-0.05 * w, 0.62 * w)], "#DDA38A", 2.2)
    a.stroke([(0.25 * w, 0.35 * w), (0.5 * w, 0.42 * w), (0.7 * w, 0.33 * w)], "#6E3F2B", 1.0)


def rawcup(a, fill="#B9765A", line="#6E3F2B"):
    """A cup of clay on the wheel, not fired yet. It has no handle, because a handle cannot turn on a wheel between two hands."""
    a.shape(spline([(-0.75, 1.55), (-0.68, 0.6), (-0.42, 0.08), (0, 0.02), (0.42, 0.08), (0.68, 0.6), (0.75, 1.55), (0, 1.5)]), fill, line, 1.3)
    a.shape(oval((0, 1.55), 0.75, 0.17), "#8A5540", line, 1.1)


def redrock(a, w=1.0):
    """A rock with rusty red bands, as many iron ores have."""
    p = np.array([(-w, 0.05), (-0.92 * w, 0.7 * w), (-0.4 * w, 1.15 * w), (0.2 * w, 1.05 * w), (0.75 * w, 1.2 * w), (1.05 * w, 0.55 * w), (0.9 * w, 0.03)])
    a.shape(p, "#A64B33", "#4E1F14", 1.4)
    for y, col in ((0.25, "#7C2F1F"), (0.55, "#C97A5C"), (0.85, "#7C2F1F")):
        q = np.array([(x, (y + 0.05 * math.sin(6 * x / w)) * w) for x in np.arange(-w, 1.05 * w, 0.03)])
        q = q[inside(p, q)]
        a.stroke(q, col, 2.6, soft=False)
    a.shape(p, "none", "#4E1F14", 1.4)


def shoe(a):
    """A brown leather shoe without laces, 2.4 units wide, on the line y = 0."""
    a.shape(spline([(-1.05, 0.25), (-1.1, 1.0), (-0.85, 1.22), (-0.3, 1.12), (0.05, 0.85), (0.75, 0.68), (1.15, 0.42), (1.12, 0.2), (0, 0.16)]), "#9A5A2C", "#4E2A10", 1.4)
    a.shape(box(-1.12, 0.0, 1.15, 0.22, 0.08), "#4E2A10", "#2E1808", 1.0)
    a.shape(spline([(-0.98, 1.08), (-0.6, 1.02), (-0.32, 1.1), (-0.6, 1.2)]), "#4E2A10", None)
    a.stroke([(-0.25, 1.05), (-0.1, 0.72), (0.1, 0.5), (0.25, 0.25)], "#4E2A10", 1.0)
    a.stroke([(0.5, 0.58), (0.85, 0.46)], "#D49A6A", 2.0, soft=False)


def boll(a, r=0.42):
    """A ripe boll: white hairs that come out of a brown case. The middle is at (0, 0)."""
    for t in (200, 250, 290, 340):
        g = math.radians(t)
        a.shape(spline([(0, -0.1 * r), (0.75 * r * math.cos(g - 0.35), 0.8 * r * math.sin(g - 0.35)), (1.4 * r * math.cos(g), 1.25 * r * math.sin(g)), (0.75 * r * math.cos(g + 0.35), 0.8 * r * math.sin(g + 0.35))]), "#A97B4A", "#5E4020", 0.9)
    for x, y in ((-0.5, 0), (0.5, 0), (0, 0.5), (0, -0.2), (-0.35, 0.4), (0.35, 0.4)):
        a.dot((x * r, y * r + 0.1 * r), 0.55 * r, "#FFFFFF", "#8C93A0", 1.0)
    a.dot((0, 0.18 * r), 0.55 * r, "#FFFFFF")


def leaf(a, p, r, turn):
    g = math.radians(turn)
    q = [(0, 0), (0.45 * r, 0.32 * r), (r, 0), (0.45 * r, -0.32 * r)]
    a.shape(spline([(p[0] + x * math.cos(g) - y * math.sin(g), p[1] + x * math.sin(g) + y * math.cos(g)) for x, y in q]), LEAF, LEAF_LINE, 1.0)


def cotton(a, small=False):
    """A cotton bush, 2.6 units wide and 3 high, on the line y = 0."""
    stem = "#7E6A3A"
    ends = [(-0.95, 1.55), (0.95, 1.65), (-0.55, 2.45), (0.6, 2.5), (0.0, 2.85)] if not small else [(-0.75, 1.65), (0.75, 1.75), (0.0, 2.6)]
    a.stroke([(0, 0), (0.03, 1.2), (0, ends[-1][1] - 0.2)], stem, 3.0)
    for x, y in ends[:-1]:
        a.stroke([(0, 0.55 * y), (0.6 * x, 0.72 * y), (x, y - 0.2)], stem, 2.2)
        leaf(a, (0.55 * x, 0.68 * y), 0.62, 200 if x < 0 else -20)
        leaf(a, (0.3 * x, 0.6 * y), 0.5, 120 if x < 0 else 60)
    leaf(a, (0, 1.9), 0.5, 155)
    leaf(a, (0, 1.7), 0.5, 25)
    for x, y in ends:
        boll(a.sub((x, y)), 0.36 if not small else 0.42)


def spool(a, fill="#FFFFFF", line="#8C93A0"):
    """White thread on a spool, on the line y = 0, 1.5 units wide and 2 high."""
    a.shape(box(-0.75, 0.0, 0.75, 0.28, 0.08), "#DDAE74", "#7A4B22", 1.2)
    a.shape(box(-0.62, 0.28, 0.62, 1.72, 0.05), fill, line, 1.2)
    for y in np.arange(0.4, 1.7, 0.12):
        a.stroke([(-0.61, y), (0.61, y + 0.06)], line, 0.8, soft=False)
    a.shape(box(-0.75, 1.72, 0.75, 2.0, 0.08), "#DDAE74", "#7A4B22", 1.2)
    a.stroke([(0.62, 1.2), (1.1, 0.9), (1.0, 0.35), (1.5, 0.12)], line, 2.6)
    a.stroke([(0.62, 1.2), (1.1, 0.9), (1.0, 0.35), (1.5, 0.12)], fill, 1.4)


def pump(a, fill="#E4793C", line="#7A3512"):
    """An oil pump, 3.4 units wide and 2.6 high: a beam that nods on a frame. The well is at x = 1.4."""
    a.shape(np.array([(-0.55, 0), (-0.3, 0), (0.05, 1.7), (-0.1, 1.7)]), fill, line, 1.1)
    a.shape(np.array([(0.55, 0), (0.3, 0), (-0.05, 1.7), (0.1, 1.7)]), fill, line, 1.1)
    a.stroke([(-0.3, 0.7), (0.3, 0.7)], line, 2.0, soft=False)
    a.shape(tube([(-1.35, 1.5), (1.2, 1.98)], 0.24), fill, line, 1.2)
    a.shape(spline([(1.1, 1.55), (1.42, 1.65), (1.45, 2.15), (1.2, 2.5), (1.02, 2.3)]), fill, line, 1.2)
    a.dot((0, 1.74), 0.16, "#46505C", INK, 1.0)
    a.shape(box(-1.75, 0.0, -1.0, 0.55, 0.06), "#7C8AA0", "#46505C", 1.1)
    a.stroke([(-1.35, 1.5), (-1.35, 0.55)], "#46505C", 2.4, soft=False)
    a.stroke([(1.44, 1.7), (1.44, 0.2)], "#46505C", 2.0, soft=False)
    a.shape(box(1.24, 0, 1.64, 0.32, 0.04), "#7C8AA0", "#46505C", 1.1)


def arrow(c, p, q, bend=0.0, width=4.0, color="#C2562E"):
    """A thick soft arrow from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + bend * np.array([-d[1], d[0]])
    a = Art(c)
    e = q - m
    e = e / np.linalg.norm(e)
    n = np.array([-e[1], e[0]])
    a.stroke([p, m, q - 0.2 * e], color, width)
    a.shape([q, q - 0.42 * e + 0.24 * n, q - 0.42 * e - 0.24 * n], color, None)


def basket(a, sign):
    """A basket, 4 units wide and 1.3 high, on the line y = 0. Draw first what lies in it. `sign` is "plant", "animal" or "ground"."""
    p = np.array([(-1.75, 0.0), (1.75, 0.0), (2.0, 1.3), (-2.0, 1.3)])
    a.shape(p, "#E3B778", "#7A4B22", 1.4)
    for y in (0.33, 0.66, 0.98):
        a.stroke([(-1.8 - 0.19 * y, y), (1.8 + 0.19 * y, y)], "#B57F45", 1.0, soft=False)
    a.shape(box(-2.1, 1.18, 2.1, 1.42, 0.1), "#CF9C5B", "#7A4B22", 1.3)
    a.shape(oval((0, 0.6), 0.62, 0.52), "#FFFFFF", "#7A4B22", 1.2)
    b = a.sub((0, 0.6), 0.24)
    if sign == "plant":
        tree(b.sub((0, -1.75), 0.85), h=4.2, w=1.5)
    elif sign == "animal":
        sheep(b.sub((-0.15, -1.45), 1.15))
    else:
        b.shape(spline([(-2.0, -1.2), (-0.9, 0.6), (-0.1, 1.4), (0.8, 0.5), (2.0, -1.2)]), "#A9764A", "#5E4526", 1.0)
        b.stroke([(-1.35, -0.4), (0, -0.2), (1.3, -0.4)], "#5E4526", 0.9)


def cardpic(a, what):
    """The picture of a place where cloth begins, 2.4 units high, on the line y = 0."""
    if what == "cotton":
        cotton(a.sub(s=0.78), small=True)
    elif what == "sheep":
        sheep(a.sub((-0.15, 0.2), 0.85))
    else:
        pump(a.sub((0, 0.2), 0.75))


# the nine things of the three baskets: name, material, basket
NINE = [("spoon", "wood", "plant"), ("jumper", "wool", "animal"), ("glass", "glass", "ground"), ("shirt", "cloth", "plant"), ("pan", "metal", "ground"), ("shoe", "leather", "animal"),
        ("book", "paper", "plant"), ("cup", "pottery", "ground"), ("bottle", "plastic", "ground")]


def nine(a, k):
    """Thing k of the nine, about 2.4 units high, on the line y = 0."""
    name, material, _ = NINE[k]
    if name == "jumper":
        jumper(a)
    elif name == "shoe":
        shoe(a)
    else:
        thing(a, name, material)


# where thing k lies: x, y, size, turn, in centimetres of the page
BASKETS = {"plant": 2.25, "animal": 6.73, "ground": 11.21}
PLACE = {0: (1.05, 1.62, 0.9, 12), 3: (2.2, 1.7, 0.72, 0), 6: (3.42, 1.7, 0.66, -6), 1: (6.0, 1.72, 0.76, 0), 5: (7.68, 2.02, 0.68, 0),
         2: (9.78, 1.68, 0.85, 6), 4: (10.78, 2.0, 0.52, 14), 7: (11.98, 1.86, 0.62, 0), 8: (12.68, 1.72, 0.76, -6)}


def baskets(c, some=range(9)):
    """The three baskets with the things of `some` in them."""
    for k in some:
        x, y, s, t = PLACE[k]
        nine(Art(c, (x, y), s, turn=t), k)
    for sign, x in BASKETS.items():
        basket(Art(c, (x, 0.72), 1.0), sign)


def outlines():
    """The baskets and the nine things as short paths for interactive/three-baskets/figure.js."""
    import _s1
    from _s1_02 import _Pen
    keep, _s1.pattern = _s1.pattern, lambda *a, **k: None
    try:
        p = _Pen()
        for sign, x in BASKETS.items():
            basket(Art(p, (x, 0.72), 1.0), sign)
        things = []
        for k in range(9):
            q, big = _Pen(), _Pen()
            x, y, s, t = PLACE[k]
            nine(Art(q, (x, y), s, turn=t), k)
            nine(Art(big, (6.73, 5.3), 1.25), k)
            things.append([list(BASKETS).index(NINE[k][2]), q.out, big.out])
    finally:
        _s1.pattern = keep
    return json.dumps([p.out, things], separators=(",", ":"))


__all__ = ["BASKETS", "EARTH", "FIRE", "GRASS", "LEAF", "MATERIALS", "NINE", "PLACE", "WATER", "WATER_EDGE", "WOOL", "WOOL_LINE", "YARN", "YARN_LINE", "arrow", "basket", "baskets", "boll",
           "cards", "floor", "four", "sandheap", "table_card", "tabletop",
           "cardpic", "chips", "clay", "cotton", "fire", "fleece", "furnace", "hat", "jumper", "leaf", "log", "nine", "outlines", "pump", "rawcup", "redrock", "sheep", "shoe", "spool", "tree",
           "vat", "yarn"]
