"""Shared by the figures of S15, Chapter 11: a flask and a glass, a whole burette and a part of it drawn large, an eye, ions with their
charge, bread and cheese, a drop, and the numbers of the sums. All lengths are in centimetres on the page, after page().

The pink of phenolphthalein is a real colour, so the programs that use it say COLOURS = "real". Words beside each glass say the same as
the pink does. The scale of a burette grows downward, and value() is the only place where this happens.
"""

import csv
import math
from pathlib import Path

from _s15 import GREY, MARK, STRUT, WATER

from chb.figlib import FILL, tint
from chb.figlib import chem as ch

ROOT = Path(__file__).resolve().parents[2]
PINK, FAINT, STRONG = "#EE7FB4", "#FBDCE9", "#F29CC4"
CRUST, CRUMB, CHEESE = "#A9652B", "#F3DDB3", "#F6C445"       # the edge of the bread, its inside, the cheese
CLEAR = tint(WATER, 0.88)

# The run of ex:bur-hydrochloric, in mL, mol/L and mmol
ACID_ML, BASE_ML, BASE = 20.0, 17.5, 0.100
HPLUS = BASE_ML * BASE
assert f"{HPLUS:.3f} {HPLUS / ACID_ML:.4f}" == "1.750 0.0875"


def readings():
    """The simulated readings of data/P2/vinegar-titration: (run, start, end) as words."""
    with (ROOT / "data/P2/vinegar-titration/extract/readings.csv").open(encoding="utf-8") as f:
        return [(r["titration"], r["start_mL"], r["end_mL"]) for r in csv.DictReader(r for r in f if not r.startswith("#"))]


def words(c, x, y, lines, step=0.42, **how):
    """Lines of text under each other, the first at the height y."""
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x, y - step * k), STRUT + t, **how)


# --------------------------------------------------------------------------------------------------------------- vessels
OUTLINE = [(0.92, 0.0), (1.0, 0.1), (0.98, 0.24), (0.34, 1.9), (0.34, 2.6)]          # half of the width, height


def half(z):
    """Half of the width of the flask at the height z, for s = 1."""
    for (r0, z0), (r1, z1) in zip(OUTLINE, OUTLINE[1:], strict=False):
        if z <= z1:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return OUTLINE[-1][0]


def flask(c, x, y, s=1.0, level=0.9, colour=CLEAR):
    """A flask with sloping sides, the middle of its foot at (x, y), 2 s wide and 2.6 s high. level is the height of the liquid."""
    part = [p for p in OUTLINE if p[1] < level] + [(half(level), level)]
    c.path([(x + s * r, y + s * z) for r, z in part] + [(x - s * r, y + s * z) for r, z in reversed(part)], closed=True, color=None, fill=colour, layer=FILL)
    c.segment((x - s * half(level), y + s * level), (x + s * half(level), y + s * level), color=WATER, width=0.8)
    c.path([(x - s * r, y + s * z) for r, z in reversed(OUTLINE)] + [(x + s * r, y + s * z) for r, z in OUTLINE], width=1.2)


def glass(c, x, y, w, h, level, colour=CLEAR):
    """A glass with straight sides, the middle of its foot at (x, y). level is the height of the liquid in cm."""
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level), (x - w / 2, y + level)], closed=True, color=None, fill=colour, layer=FILL)
    c.segment((x - w / 2, y + level), (x + w / 2, y + level), color=WATER, width=0.8)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.3)


def drop(c, x, y, s=0.14, colour=CLEAR):
    """A falling drop with its middle at (x, y)."""
    pts = [(x + s * math.cos(math.radians(a)), y + s * math.sin(math.radians(a))) for a in range(150, 391, 12)]
    c.path([(x, y + 2.1 * s), *pts], closed=True, width=0.7, fill=colour)


def cloud(c, x, y, w, h, colour=PINK):
    """A cloud of colour under the place where a drop fell in, its top at (x, y)."""
    for u, v, r in ((-0.22, 0.3, 0.2), (0.2, 0.34, 0.22), (0.0, 0.2, 0.2), (-0.05, 0.6, 0.24), (0.16, 0.72, 0.15), (-0.2, 0.75, 0.13)):
        c.circle((x + u * w, y - v * h), r * w, n=24, color=None, fill=colour)


def tip(c, x, y, s=1.0):
    """The lower end of a burette with its tap: the opening is at (x, y). Gives the height of the top, where the tube begins."""
    c.path([(x - 0.05 * s, y), (x + 0.05 * s, y), (x + 0.09 * s, y + 0.4 * s), (x + 0.09 * s, y + 0.95 * s), (x - 0.09 * s, y + 0.95 * s),
            (x - 0.09 * s, y + 0.4 * s)], closed=True, width=0.8, fill=CLEAR)
    c.rounded_rect(x - 0.24 * s, y + 0.5 * s, x + 0.24 * s, y + 0.72 * s, 0.03, width=0.8, fill="white")
    c.segment((x + 0.24 * s, y + 0.61 * s), (x + 0.42 * s, y + 0.61 * s), width=1.4)
    c.segment((x + 0.42 * s, y + 0.44 * s), (x + 0.42 * s, y + 0.78 * s), width=1.8)
    return y + 0.95 * s


def burette(c, x, y, high, reading=0.0, w=0.44, s=1.0, numbers=(0, 10, 20, 30, 40, 50), left=True):
    """A whole burette of 50 mL with its opening at (x, y). high is the height of the scale. Gives the function from mL to a height."""
    foot = tip(c, x, y, s) + 0.18
    r = w / 2

    def at(v):
        return foot + 0.12 + high * (1 - v / 50)

    c.path([(x - 0.09 * s, foot - 0.18), (x + 0.09 * s, foot - 0.18), (x + r, foot), (x + r, at(reading)), (x - r, at(reading)), (x - r, foot)],
           closed=True, color=None, fill=CLEAR, layer=FILL)
    c.segment((x - r, at(reading)), (x + r, at(reading)), color=WATER, width=1.0)
    c.path([(x - r, at(0) + 0.35), (x - r, foot), (x - 0.09 * s, foot - 0.18)], width=1.0)
    c.path([(x + r, at(0) + 0.35), (x + r, foot), (x + 0.09 * s, foot - 0.18)], width=1.0)
    side = -1 if left else 1
    for v in range(0, 51, 2 if high > 3 else 5):
        c.segment((x + side * r, at(v)), (x + side * (r - (0.6 * w if v % 10 == 0 else 0.3 * w)), at(v)), width=0.6)
    for v in numbers:
        c.text((x + side * (r + 0.06), at(v)), str(v), pos="left" if left else "right", gap=1)
    return at


def wave(x0, x1, y, n=16):
    """The torn edge of a part of a tube."""
    return [(x0 + (x1 - x0) * i / n, y + 0.07 * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


def curve(x, y, r, deep):
    """The curved surface of water in a tube with half of the width r, with its lowest point at (x, y)."""
    return [(x + r * u, y + deep * abs(u) ** 2.4) for u in [i / 10 - 1 for i in range(21)]]


def part(c, x, y0, y1, w, first, last, reading, deep=0.16, side=-1, name=""):
    """A part of a burette, drawn large, from `first` mL at the height y1 down to `last` mL at the height y0, with a line for each tenth.
    The lowest point of the liquid stands at `reading`. Gives the function from mL to a height."""
    r = w / 2

    def at(v):
        return y1 - (v - first) / (last - first) * (y1 - y0)

    low, top = y0 - 0.15, y1 + 0.15
    surface = curve(x, at(reading), r, deep)
    c.path([*surface, *reversed(wave(x - r, x + r, low))], closed=True, color=None, fill=CLEAR, layer=FILL)
    c.path(surface, color=WATER, width=1.4)
    for s in (-1, 1):
        c.segment((x + s * r, low), (x + s * r, top), width=1.1)
    c.path(wave(x - r, x + r, low), color="muted", width=0.6)
    c.path(wave(x - r, x + r, top), color="muted", width=0.6)
    for k in range(math.ceil(10 * first - 1e-6), math.floor(10 * last + 1e-6) + 1):
        long = 0.6 if k % 10 == 0 else 0.42 if k % 5 == 0 else 0.27
        c.segment((x + side * r, at(k / 10)), (x + side * (r - long * w), at(k / 10)), width=0.9 if k % 10 == 0 else 0.6)
        if k % 10 == 0:
            c.text((x + side * (r + 0.08), at(k / 10)), str(k // 10), pos="left" if side < 0 else "right", gap=1)
    if name:
        c.text((x, low - 0.42), STRUT + name)
    return at


# ---------------------------------------------------------------------------------------------------------------- people
def eye(c, x, y, s=0.42, to=-1, turn=0.0):
    """An eye from the side with its front at (x, y). It looks to the left with to = -1, turned up by `turn` degrees."""
    a = math.radians(turn)

    def p(u, v):
        return x + to * (u * math.cos(a) - v * math.sin(a)) * s, y + (u * math.sin(a) + v * math.cos(a)) * s

    lid = [p(-1.0 + math.cos(math.radians(t)), 0.62 * math.sin(math.radians(t))) for t in range(-62, 63, 8)]
    c.path([p(-1.9, 0), *lid], closed=True, width=1.0, fill="white")
    c.path([p(-0.13 - 0.16 * math.cos(math.radians(t)) ** 2, 0.3 * math.sin(math.radians(t))) for t in range(0, 360, 20)], closed=True, width=0.7, fill=tint("ink", 0.3))


def head(c, x, y, r=0.5, to=-1, colour=GREY):
    """A person from the side: a head with safety glasses, and the shoulders. The person looks to the left with to = -1."""
    c.path([(x - 1.25 * r, y - 3.1 * r), (x - 1.15 * r, y - 1.9 * r), (x - 0.5 * r, y - 1.35 * r), (x + 0.5 * r, y - 1.35 * r), (x + 1.15 * r, y - 1.9 * r), (x + 1.25 * r, y - 3.1 * r)],
           closed=True, width=1.0, fill=tint(colour, 0.7))
    c.path([(x - 0.28 * r, y - 1.4 * r), (x + 0.28 * r, y - 1.4 * r), (x + 0.28 * r, y - 0.8 * r), (x - 0.28 * r, y - 0.8 * r)], closed=True, width=0.8, fill="white")
    c.circle((x, y), r, n=40, width=1.0, fill="white")
    c.path([(x + to * 0.98 * r, y - 0.05 * r), (x + to * 1.22 * r, y - 0.22 * r), (x + to * 0.95 * r, y - 0.3 * r)], width=1.0)
    c.rounded_rect(*sorted((x + to * 0.35 * r, x + to * 1.12 * r))[:1], y - 0.08 * r, max(x + to * 0.35 * r, x + to * 1.12 * r), y + 0.42 * r, 0.06, width=1.2, fill=tint(WATER, 0.7))
    c.segment((x + to * 0.35 * r, y + 0.2 * r), (x - to * 0.7 * r, y + 0.12 * r), width=1.2)


# ------------------------------------------------------------------------------------------------------------ particles
def ion(c, x, y, s, r=0.27):
    """One ion or molecule with its middle at (x, y), and its charge as a sign beside it. H+ and OH- are balls with marks, and an ion of
    one other atom has its letters."""
    if s in ("Na+", "Cl-"):
        ch.molecule(c, (x, y), s, r=1.25 * r, show="symbol")
        return
    ch.molecule(c, (x, y), {"H+": "H", "OH-": "OH"}.get(s, s), r=r)
    if s[-1] in "+-":
        c.label((x + (0.36 if s == "H+" else 0.72) * r / 0.5 + 0.1, y + 0.8 * r), s[-1], pos="center", size="small")


def rows(c, x, y, things, cols, dx, dy, draw=ion, **how):
    """Things in rows of cols round the middle (x, y). draw(c, u, v, thing) draws one of them."""
    lines = math.ceil(len(things) / cols)
    for i, t in enumerate(things):
        k, j = divmod(i, cols)
        inrow = min(cols, len(things) - k * cols)
        draw(c, x + (j - (inrow - 1) / 2) * dx, y + ((lines - 1) / 2 - k) * dy, t, **how)


def ion_box(c, x, y, w, h, things, cols, name, dx=0.98, dy=0.82, **how):
    """A box with ions, its lower left corner at (x, y), and its name under it."""
    c.rounded_rect(x, y, x + w, y + h, 0.08, width=1.1, fill=CLEAR if things else "white")
    if things:
        rows(c, x + w / 2, y + h / 2, things, cols, dx, dy, **how)
    c.text((x + w / 2, y - 0.36), STRUT + name)


# ----------------------------------------------------------------------------------------------------------------- food
def bread(c, x, y, s=1.0):
    """A slice of bread from the front with its middle at (x, y), 1.1 s wide and high."""
    def edge(k):
        w = h = 0.55 * s * k
        right = [(x + 0.62 * w + 0.38 * w * math.cos(math.radians(a)), y + 0.52 * h + 0.42 * h * math.sin(math.radians(a))) for a in range(-40, 101, 20)]
        return [(x - 0.84 * w, y - h), (x + 0.84 * w, y - h), (x + 0.84 * w, y + 0.15 * h), *right, *[(2 * x - u, v) for u, v in reversed(right)], (x - 0.84 * w, y + 0.15 * h)]
    c.path(edge(1.0), closed=True, width=0.6, fill=CRUST)
    c.path(edge(0.84), closed=True, color=None, fill=CRUMB)


def cheese(c, x, y, s=1.0):
    """A slice of cheese with three holes, 0.9 s wide."""
    r = 0.45 * s
    c.rounded_rect(x - r, y - r, x + r, y + r, 0.08 * s, width=0.7, fill=CHEESE)
    for u, v, q in ((-0.4, 0.35, 0.18), (0.35, 0.1, 0.24), (-0.2, -0.45, 0.15)):
        c.circle((x + u * r, y + v * r), q * r, n=20, width=0.4, fill=tint(CRUST, 0.45))


def over(c, x, y, w, h):
    """The frame of a thing that is left over, with its middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, color=MARK, width=1.2, dash="dashed")


# ----------------------------------------------------------------------------------------------------------------- sums
def card(c, x, y, w, h, lines, colour=GREY):
    """A place on a road: words in a frame with the middle at (x, y)."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.14, color=colour, width=1.0, fill=tint(colour, 0.92))
    words(c, x, y + 0.21 * (len(lines) - 1), lines)


__all__ = ["ACID_ML", "BASE", "BASE_ML", "CHEESE", "CLEAR", "CRUMB", "CRUST", "FAINT", "GREY", "HPLUS", "MARK", "PINK", "STRONG", "STRUT", "WATER", "bread",
           "burette", "card", "cheese", "cloud", "curve", "drop", "eye", "flask", "glass", "half", "head", "ion", "ion_box", "over", "part", "readings", "rows",
           "tip", "words"]
