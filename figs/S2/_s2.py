"""Shared by the figures of S2. The people, the materials and the pots are those of S1 (../S1/_s1.py), and nobody draws them again.

The book tool puts only the helpers of this folder into the hash of a picture. So this file holds the sha256 of _s1.py. When _s1.py has
changed, look at a few pictures of S2, write the new number here, and draw all pictures of S2 again.

New here: a clock, a pool of water with its lines, the dashed arrow of water that nobody can see in the air, the Sun, the wind, a tray,
a star of water, a sock, a yard, and white cards with a letter."""

import hashlib
import importlib.util
import math
import pathlib

import numpy as np

from chb.figlib import FULL, MAIN

S1_SHA256 = "4d1d95961d9855ea9ccc0966c2d51e4875c276d041145e4cbd9a0029114a4f35"


def _load():
    f = pathlib.Path(__file__).resolve().parent.parent / "S1" / "_s1.py"
    if not f.is_file():
        raise SystemExit("figs/S2 needs figs/S1/_s1.py. In a small worktree: git sparse-checkout add /figs/S1/_s1.py")
    got = hashlib.sha256(f.read_bytes()).hexdigest()
    if got != S1_SHA256:
        raise SystemExit(f"figs/S1/_s1.py has changed. Write S1_SHA256 = \"{got}\" into figs/S2/_s2.py and draw the pictures of S2 again.")
    spec = importlib.util.spec_from_file_location("_s1", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_s1 = _load()
CM, INK, MATERIALS, PEOPLE, STRUT, TEA, WATER, WATER_EDGE, WORD = (
    _s1.CM, _s1.INK, _s1.MATERIALS, _s1.PEOPLE, _s1.STRUT, _s1.TEA, _s1.WATER, _s1.WATER_EDGE, _s1.WORD)
WALL, FLOOR, TABLE, TABLE_EDGE = _s1.WALL, _s1.FLOOR, _s1.TABLE, _s1.TABLE_EDGE
Art, apple, bowl, box, card, dense, drop, flat = _s1.Art, _s1.apple, _s1.bowl, _s1.box, _s1.card, _s1.dense, _s1.drop, _s1.flat
ground, hand, hoops, inside, jug, lens, number, oval = _s1.ground, _s1.hand, _s1.hoops, _s1.inside, _s1.jug, _s1.lens, _s1.number, _s1.oval
page, pattern, person, pot, shadow, spline, spoon, strip = _s1.page, _s1.pattern, _s1.person, _s1.pot, _s1.shadow, _s1.spline, _s1.spoon, _s1.strip
table, teddy, thing, towel, tube = _s1.table, _s1.teddy, _s1.thing, _s1.towel, _s1.tube

SKY, YARD, YARD_LINE, GRASS = "#E4F3FA", "#E6D3AB", "#C2A46E", "#8CC27A"
CHALK, DUST = "#FFFFFF", "#A98A56"
TRAY, TRAY_LINE = "#34507E", "#1B2C49"


# ---------------------------------------------------------------------------------------------- places
def floor(c, b, y, under=FLOOR):
    """The floor of one picture of a strip, y centimetres above its foot, and the edge of the picture again."""
    ground(c, *b, floor=b[1] + y, wall=None, under=under)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)


def yard(c, b, y, sun=None, n=None):
    """A yard under the sky in the box b, with the edge of the yard y centimetres above its foot, the Sun at `sun`, and the
    number n of the picture again, because the sky covers it."""
    a = ground(c, *b, floor=b[1] + y, wall=SKY, under=YARD)
    if sun:
        the_sun(Art(c, sun, 0.55))
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    if n:
        number(c, (b[0] + 0.5, b[3] - 0.5), n)
    return a


def four(c, height):
    """Four pictures with numbers in two rows. Gives the box of each."""
    h = height / 2
    return [*strip(c, 2, FULL, h, y0=CM * h), *strip(c, 2, FULL, h, first=3)]


def cards(c, height, names, per=4):
    """White cards with a letter or a number in the corner, `per` in a row. Gives the place of the thing on each: 1 unit is about 1 cm."""
    rows = -(-len(names) // per)
    w, h = (CM * FULL - 0.1 - 0.25 * (per - 1)) / per, (CM * height - 0.1 - 0.25 * (rows - 1)) / rows
    a, out = Art(c), []
    for k, name in enumerate(names):
        x, y = 0.05 + k % per * (w + 0.25), 0.05 + (rows - 1 - k // per) * (h + 0.25)
        a.shape(box(x, y, x + w, y + h, 0.25), "#FFFFFF", "#C9B99C", 1.2)
        c.text((x + 0.42, y + h - 0.45), rf"\textbf{{{name}}}", size="LARGE", color=INK)
        out.append(Art(c, (x + w / 2, y + 0.55), min((h - 1.35) / 2.4, w / 3.1)))
    return out


# ---------------------------------------------------------------------------------------------- time
def clock(a, hour, minute=0, sector=0):
    """A clock with its middle at (0, 0) and a radius of one unit. `sector` colours the first minutes after the full hour."""
    a.shape(oval((0, 0), 1.0, 1.0, n=60), "#FFFFFF", INK, 1.8)
    if sector:
        t = np.radians(90 - np.linspace(0, 6 * sector, 24))
        a.shape([(0, 0), *np.stack([0.86 * np.cos(t), 0.86 * np.sin(t)], axis=1)], "#F6C34C", None)
    for k in range(12):
        t, r = math.radians(30 * k), 0.68 if k % 3 == 0 else 0.8
        a.stroke([(r * math.cos(t), r * math.sin(t)), (0.9 * math.cos(t), 0.9 * math.sin(t))], INK, 2.0 if k % 3 == 0 else 1.0)
    for t, r, w in ((90 - 30 * (hour + minute / 60), 0.46, 3.4), (90 - 6 * minute, 0.7, 2.0)):
        a.stroke([(0, 0), (r * math.cos(math.radians(t)), r * math.sin(math.radians(t)))], INK, w)
    a.dot((0, 0), 0.07)


# ---------------------------------------------------------------------------------------------- water
POOL = [(-1.0, 0.02), (-0.78, 0.34), (-0.3, 0.42), (0.12, 0.36), (0.55, 0.45), (0.95, 0.2), (1.0, -0.1), (0.6, -0.36), (0.1, -0.33), (-0.4, -0.43), (-0.85, -0.28)]


def rim(k=1.0, pts=POOL, at=(0.0, 0.0)):
    """The edge of a pool of water that is seen a little from above, k times as large as at the start, round `at`."""
    return spline([(at[0] + k * (x - at[0]), at[1] + k * (y - at[1])) for x, y in pts])


def pool(a, pts, shine=True, line=WATER_EDGE):
    """A pool of water with this edge, with two bright strokes on it."""
    p = np.asarray(pts, float)
    a.shape(p, WATER, line, 1.4)
    if shine:
        (x0, y0), (x1, y1) = p.min(axis=0), p.max(axis=0)
        m, w, h = (x0 + x1) / 2, x1 - x0, y1 - y0
        for u, v, n in ((-0.16, 0.16, 0.13), (0.0, -0.1, 0.09)):
            y = (y0 + y1) / 2 + v * h
            a.stroke([(m + (u - n) * w, y), (m + (u + n) * w, y)], "#FFFFFF", 2.2)


def away(a, p, h=1.6, sway=0.13, color=WATER_EDGE):
    """A dashed arrow that goes up from p. It says: this way goes the water that nobody can see."""
    x, y = p
    t = np.linspace(0, 1, 60)
    q = np.stack([x + sway * np.sin(2 * math.pi * t) * h / 1.6, y + h * t], axis=1)
    for k in range(0, 54, 11):
        a.stroke(q[k:k + 7], color, 2.4, soft=False)
    e = q[-1]
    a.shape([(e[0] - 0.15, e[1] - 0.08), (e[0] + 0.15, e[1] - 0.08), (e[0], e[1] + 0.2)], color, color, 0.8)


def star(a, wet=1.0, color=WATER):
    """A star that a wet finger painted, one unit from the middle to a tip. `wet` from 1 to 0: the middle stays longest."""
    tips = [(math.cos(math.radians(90 + 144 * k)), 0.62 * math.sin(math.radians(90 + 144 * k))) for k in range(6)]
    for p, q in zip(tips, tips[1:], strict=False):
        s = np.linspace(0, 1, 60)[:, None]
        r = np.asarray(p) + s * (np.asarray(q) - np.asarray(p))
        r = r[np.hypot(r[:, 0], r[:, 1] / 0.62) <= wet * 1.02]
        if len(r) > 1:
            a.stroke(r, color, 5.0 * (0.55 + 0.45 * wet) * a.size, soft=False)


def tray(a, w=2.0, h=0.85):
    """A dark plastic tray with an edge, seen a little from above, 2 w units wide. Its middle is at (0, 0)."""
    def ring(k, d=0.0):
        return dense([(-k * w, -k * h + d), (k * w, -k * h + d), (0.84 * k * w, k * h + d), (-0.84 * k * w, k * h + d)], 0.4)

    a.shape(ring(1.0, -0.12), TRAY_LINE, TRAY_LINE, 1.2)
    a.shape(ring(1.0), "#5673A6", TRAY_LINE, 1.3)
    a.shape(ring(0.91), TRAY, TRAY_LINE, 1.0)


def bowl_over(a, w=1.3):
    """A clear plastic bowl that stands upside down on the line y = 0. Draw first what is under it."""
    side = spline([(-w, 0.0), (-0.97 * w, 0.42 * w), (-0.62 * w, 0.8 * w), (0, 0.88 * w), (0.62 * w, 0.8 * w), (0.97 * w, 0.42 * w), (w, 0.0)], closed=False)
    a.shape([*side, *[(x, -0.24 * math.sqrt(max(0, w * w - x * x))) for x in np.linspace(w, -w, 20)]], "#FCEBAE", None, opacity=0.38)
    a.stroke(side, "#8A6A1E", 1.6, soft=False)
    a.c.path(a.T(oval((0, 0), w, 0.24 * w)), closed=True, color="#8A6A1E", width=1.6, layer=MAIN)
    a.stroke([(-0.78 * w, 0.3 * w), (-0.68 * w, 0.55 * w), (-0.45 * w, 0.7 * w)], "#FFFFFF", 2.6)


# ---------------------------------------------------------------------------------------------- weather and things
def the_sun(a):
    """The Sun, one unit from the middle to the end of its rays."""
    for k in range(12):
        t = math.radians(30 * k)
        a.stroke([(0.72 * math.cos(t), 0.72 * math.sin(t)), (math.cos(t), math.sin(t))], "#E8A317", 2.4)
    a.dot((0, 0), 0.58, "#FFD447", "#E8A317", 1.4)


def gust(a, w=2.0):
    """Three lines of wind that blows to the right, w units long."""
    for y, x0, x1 in ((0.0, 0.0, 1.0), (0.32, 0.2, 0.75), (-0.32, 0.12, 0.7)):
        e = x1 * w
        r = 0.16
        a.stroke([(x0 * w, y), (0.5 * (x0 * w + e), y + 0.04), (e, y), (e + r, y + r), (e, y + 1.8 * r), (e - 0.8 * r, y + 1.1 * r)], "#7E93A6", 1.9)


def cloud(a, fill="#FFFFFF", line="#9AA3AF"):
    """A cloud, 2 units wide, on the line y = 0."""
    a.shape(spline([(-0.95, 0.05), (-1.05, 0.35), (-0.7, 0.6), (-0.35, 0.95), (0.15, 0.95), (0.4, 0.68), (0.8, 0.7), (1.02, 0.35), (0.9, 0.05), (0, 0.0)]), fill, line, 1.2)


def sock(a, color="#E4483C", line="#8E241C", drops=0):
    """A sock that hangs from (0, 0): 1.7 units high, with the foot to the right."""
    a.shape(spline([(-0.32, 0.0), (0.32, 0.0), (0.32, -0.75), (0.45, -1.0), (0.95, -1.12), (1.05, -1.42), (0.8, -1.64), (0.1, -1.64), (-0.25, -1.35), (-0.33, -0.7)]), color, line, 1.3)
    a.shape(box(-0.36, -0.22, 0.36, 0.05, 0.06), "#FFFFFF", line, 1.2)
    a.stroke([(0.62, -1.09), (0.68, -1.36), (0.62, -1.62)], line, 1.1)
    for k in range(drops):
        drop(a, ((0.1, 0.55, 0.85)[k], (-1.95, -2.05, -1.9)[k]), 0.1)


def peg(a):
    """A peg on a washing line, its middle at (0, 0)."""
    a.shape(box(-0.07, -0.22, 0.07, 0.2, 0.03), "#DDAE74", "#7A4B22", 1.0)
