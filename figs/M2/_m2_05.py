"""Shared by the figures of M2, Chapter 5: powder patterns, the lines they stand on, and small pictures of planes and rings.

Every measured line comes from the data set powder-lines (NBS Circular 539), and every computed one from its `pattern`. A pattern
is drawn with heights that go as the square root of the strength, so that a weak line can be seen. The width of a drawn peak is
0.4 degrees unless the figure says something else.
"""

import importlib.util
import math
import os

import numpy as np
from chb.figlib import physics as ph
from chb.figlib import tint

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("powder_lines", os.path.join(HERE, "..", "..", "data", "M2", "powder-lines", "fetch.py"))
data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(data)

SALT, POTASH, MARK, WRONG, GOLD = "#1D4ED8", "#B45309", "#0F6868", "#BE123C", "#F5C518"
PAIR = {"NaCl": SALT, "KCl": POTASH}
RAY = 154.06                                              # pm, the strongest X-rays of copper
RECORD = {"NaCl": 564.01, "KCl": 628.79}                  # pm, records 9003308 and 9003112


def angle(d, ray=RAY):
    """The angle 2 theta in degrees for a distance d in pm."""
    return 2 * math.degrees(math.asin(ray / (2 * d)))


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def name(hkl):
    """The numbers of a line as TeX, 220 and not (2, 2, 0)."""
    return "".join(str(i) for i in hkl)


def lines(solid, x0, x1, measured=False):
    """The lines of a solid between two angles: (numbers, angle, strength)."""
    if measured:
        return [(hkl, data.two_theta(d), s) for hkl, d, s in data.lines(solid) if x0 <= data.two_theta(d) <= x1]
    return [row for row in data.pattern(solid, top=x1) if row[1] >= x0]


def bell(x, at, wide):
    """A peak of height 1 with the full width `wide` at half its height."""
    return np.exp(-4 * math.log(2) * ((x - at) / wide) ** 2)


def trace(rows, x0, x1, wide=0.4, n=1800, root=True):
    """The curve through the peaks of the rows (numbers, angle, strength), 1 for the strength 100."""
    x = np.linspace(x0, x1, n)
    y = np.zeros(n)
    for _, at, s in rows:
        y = np.maximum(y, (math.sqrt(s / 100) if root else s / 100) * bell(x, at, wide))
    return x, y


def frame(c, box, x0, x1, ticks, numbers=True, axis=True, top=1.12, up=""):
    """The axis of a pattern: the angle 2 theta along the foot, no numbers on the upright axis."""
    f = ph.Frame(c, (x0, x1), (0, top), box=box)
    c.path([f(x0, 0), f(x1, 0)], color="ink", width=0.5)
    for t in ticks:
        c.tick(f(t, 0), (0, 1))
        if numbers:
            c.label(f(t, 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    if axis:
        c.label((box[2], box[1]), r"2\theta\,/\,{}^\circ", pos="right", gap=3, size="footnotesize")
    if up:
        c.text((box[0], box[3]), up, pos="left", size="footnotesize", gap=3)
    return f


def draw(c, f, rows, color, wide=0.4, width=1.0, fill=True, root=True):
    """A pattern in the frame."""
    x, y = trace(rows, f.xr[0], f.xr[1], wide, root=root)
    pts = f.pts(x, y)
    if fill:
        c.path([f(f.xr[0], 0), *pts, f(f.xr[1], 0)], color=None, closed=True, fill=tint(color, 0.8))
    c.path(pts, color=color, width=width)


def sticks(c, f, rows, color, width=1.4, dash="solid", root=True):
    """The lines as upright strokes."""
    for _, at, s in rows:
        c.segment(f(at, 0), f(at, math.sqrt(s / 100) if root else s / 100), color=color, width=width, dash=dash)


def numbers(c, f, rows, color="ink", least=0.0, gap=2, root=True, only=None, lift=None):
    """The three numbers over each line."""
    for hkl, at, s in rows:
        if s >= least and (only is None or hkl in only):
            y = (math.sqrt(s / 100) if root else s / 100) + (lift or {}).get(hkl, 0)
            c.label(f(at, y), name(hkl), pos="above", gap=gap, size="footnotesize", color=color)


def turn(run):
    """A random turn of a crystal from three numbers between 0 and 1 (the moving figure uses the same rule)."""
    s = [next(run) for _ in range(3)]
    a, b, d = math.sqrt(1 - s[0]), math.sqrt(s[0]), 2 * math.pi
    q = (a * math.sin(d * s[1]), a * math.cos(d * s[1]), b * math.sin(d * s[2]), b * math.cos(d * s[2]))
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


KIND = [(1, 1, 1), (2, 0, 0), (2, 2, 0), (3, 1, 1), (2, 2, 2)]                         # the first five rings of salt


def chance():
    """Numbers between 0 and 1 that are the same at each run (Park and Miller: times 16807, rest by 2147483647)."""
    k = 1953
    while True:
        k = k * 16807 % 2147483647
        yield k / 2147483647


def family(hkl):
    """All planes of one kind."""
    from itertools import permutations, product
    return sorted({tuple(s * i for s, i in zip(sign, p)) for p in permutations(hkl) for sign in product((1, -1), repeat=3)})


def spots(count, slack=1.2):
    """Where the beams of `count` crystals of salt meet a flat screen at the distance 1: a set of planes answers when it stands
    within `slack` degrees of the angle that Bragg's law asks. The beam runs along z."""
    out, run = [], chance()
    for _ in range(count):
        m = turn(run)
        for hkl in KIND:
            t = math.radians(angle(RECORD["NaCl"] / math.sqrt(sum(k * k for k in hkl))) / 2)
            for p in family(hkl):
                x, y, z = m @ np.array(p, float) / math.sqrt(sum(k * k for k in p))
                off = math.degrees(math.asin(max(-1.0, min(1.0, -z)))) - math.degrees(t)
                if abs(off) < slack:
                    r = math.hypot(x, y)
                    out.append((hkl, math.tan(2 * t) * x / r, math.tan(2 * t) * y / r))
    return out
