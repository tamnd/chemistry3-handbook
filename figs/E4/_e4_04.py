"""Shared by the figures of E4, Chapter 4: the model of the melting map, the measured loop, the start of melting of the mantle, and grains of rock.

    at = melting_map(c, (1.6, 1.4, 9.0, 6.6))       the map of diopside and anorthite with its two lines and the level line
    share, melt, left = lever(1350, 20)              share of melt, percent of anorthite in it, and what is left as crystals

The numbers come from data/E4/melting-of-minerals. Nothing is typed again here, except the formula of Hirschmann (refs/hirschmann2000).
"""

import csv
import math
import random
from pathlib import Path

from _e4_01 import (
    BACK,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    curve,
    plot,
    rect,
    tint,
    words,
)

DATA = Path(__file__).resolve().parents[2] / "data" / "E4" / "melting-of-minerals" / "extract"
OLIVINE, PYROXENE, PLAGIOCLASE, GARNET, WATER = "#5B8C2A", "#7A4A24", "#4F86C6", "#A8323E", "#2F6FB3"
ZERO, GAS = 273.15, 8.314462618


def _read(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


_TWO = {r["mineral"]: r for r in _read("two-minerals.csv")}
MOLAR = {k: float(r["molar_mass_g"]) for k, r in _TWO.items()}
MELTS = {k: float(r["melting_K"]) for k, r in _TWO.items()}
HEAT = {k: 1000 * float(r["heat_of_fusion_kJ_per_mol"]) for k, r in _TWO.items()}
_LOW = next(r for r in _read("points.csv") if r["what"].startswith("lowest"))
MEASURED_LOW = (float(_LOW["anorthite_mass_percent"]), float(_LOW["temperature_C"]))
LOOP = [(float(r["anorthite_mass_percent"]), float(r["first_crystals_C"]), float(r["last_melt_C"])) for r in _read("plagioclase.csv")]


# ------------------------------------------------------------------------------------------ the map of two minerals
def in_melt(mineral, kelvin):
    """The part of the moles that a mineral has in the melt beside its crystals: the ideal liquidus."""
    return math.exp(-HEAT[mineral] / GAS * (1 / kelvin - 1 / MELTS[mineral]))


def by_mass(x):
    """Percent of anorthite by mass, from its part of the moles."""
    a, d = x * MOLAR["anorthite"], (1 - x) * MOLAR["diopside"]
    return 100 * a / (a + d)


def by_moles(w):
    a, d = w / MOLAR["anorthite"], (100 - w) / MOLAR["diopside"]
    return a / (a + d)


def _bisect(f, a, b):
    for _ in range(100):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < 0 else (a, m)
    return (a + b) / 2


LOWEST_K = _bisect(lambda t: in_melt("diopside", t) + in_melt("anorthite", t) - 1, 1500.0, 1668.0)
LOWEST = (by_mass(in_melt("anorthite", LOWEST_K)), LOWEST_K - ZERO)
ENDS = {k: v - ZERO for k, v in MELTS.items()}


def liquidus(w):
    """The temperature in °C at which the last crystal goes, for w percent of anorthite by mass."""
    x = by_moles(w)
    mineral, part = ("diopside", 1 - x) if w < LOWEST[0] else ("anorthite", x)
    return 1 / (1 / MELTS[mineral] - GAS * math.log(part) / HEAT[mineral]) - ZERO


def lever(celsius, rock):
    """Share of melt, percent of anorthite in the melt, and the mineral that is left."""
    if celsius < LOWEST[1]:
        return 0.0, None, "all"
    if celsius >= liquidus(rock):
        return 1.0, rock, None
    if rock < LOWEST[0]:
        melt = by_mass(1 - in_melt("diopside", celsius + ZERO))
        return rock / melt, melt, "diopside"
    melt = by_mass(in_melt("anorthite", celsius + ZERO))
    return (100 - rock) / (100 - melt), melt, "anorthite"


def melting_map(c, box, ts=(1300, 1580), tticks=(1300, 1350, 1400, 1450, 1500, 1550), xticks=(0, 20, 40, 60, 80, 100), ends=True, labels=True, width=2.0, fields=False):
    """The map with its axes, two lines and the level line. Gives the function from (percent, °C) to the page."""
    at = plot(c, box, (0, 100), ts, xticks, tticks, "anorthite in percent by mass" if labels else "", "temperature in °C" if labels else "")
    top = min(ts[1], 1600)
    if fields:
        x0, y0, x1, _ = box
        rect(c, x0, y0, x1, at(0, LOWEST[1])[1], colour=None, width=0, fill=tint(PYROXENE, 0.88), layer=BACK)
        both = [(w, liquidus(w)) for w in [LOWEST[0] * i / 40 for i in range(41)]]
        c.path([at(*p) for p in [(0, LOWEST[1]), *both]], closed=True, color=None, width=0, fill=tint(PYROXENE, 0.76), layer=BACK)
        both = [(w, min(top, liquidus(w))) for w in [LOWEST[0] + (100 - LOWEST[0]) * i / 60 for i in range(61)]]
        c.path([at(*p) for p in [*both, (100, LOWEST[1])]], closed=True, color=None, width=0, fill=tint(PLAGIOCLASE, 0.76), layer=BACK)
        rest = [(w, min(top, liquidus(w))) for w in range(101)]
        c.path([at(*p) for p in [(0, top), *rest, (100, top)]], closed=True, color=None, width=0, fill=tint(MELT, 0.86), layer=BACK)
    curve(c, at, liquidus, 0, LOWEST[0], colour=PYROXENE, width=width)
    end = 100 if liquidus(100) <= top else _bisect(lambda w: liquidus(w) - top, LOWEST[0], 100)
    curve(c, at, liquidus, LOWEST[0], end, colour=PLAGIOCLASE, width=width)
    c.segment(at(0, LOWEST[1]), at(100, LOWEST[1]), color=LINE, width=width * 0.7)
    if ends:
        words(c, box[0] + 0.15, box[1] - 0.8, "diopside", pos="center", colour=PYROXENE)
        words(c, box[2] - 0.35, box[1] - 0.8, "anorthite", pos="center", colour=PLAGIOCLASE)
    return at


# ------------------------------------------------------------------------------------------ the loop of plagioclase
def _smooth(points):
    """A line through all points that never overshoots (Fritsch and Carlson)."""
    xs, ys = zip(*points)
    n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n - 1)] + [d[-1]]

    def f(x):
        i = min(max(sum(1 for v in xs if v <= x) - 1, 0), n - 2)
        h = xs[i + 1] - xs[i]
        t = (x - xs[i]) / h
        return ys[i] * (1 + 2 * t) * (1 - t) ** 2 + h * m[i] * t * (1 - t) ** 2 + ys[i + 1] * t * t * (3 - 2 * t) + h * m[i + 1] * t * t * (t - 1)

    return f


first_crystals = _smooth([(w, a) for w, a, _ in LOOP])
last_melt = _smooth([(w, b) for w, _, b in LOOP])


# ------------------------------------------------------------------------------------------ the mantle
def start_of_melting(km):
    """The start of melting of dry mantle rock in °C, for a depth in km with 3300 kg/m3 above (Hirschmann 2000)."""
    p = pressure(km)
    return 1120.661 + 132.899 * p - 5.104 * p * p


def pressure(km):
    return 3300 * 9.80665 * km * 1000 / 1e9


def rising(km, top=1350):
    return top + 0.5 * km


CROSSING = _bisect(lambda km: start_of_melting(km) - rising(km), 0.0, 120.0)


# ------------------------------------------------------------------------------------------ grains
def half(poly, p, n):
    """The part of a convex polygon with (q - p) . n <= 0."""
    out = []
    for i, a in enumerate(poly):
        b = poly[(i + 1) % len(poly)]
        u = (a[0] - p[0]) * n[0] + (a[1] - p[1]) * n[1]
        v = (b[0] - p[0]) * n[0] + (b[1] - p[1]) * n[1]
        if u <= 0:
            out.append(a)
        if u * v < 0:
            t = u / (u - v)
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out


def grains(outline, step, seed, rough=0.32):
    """A convex outline cut into grains, one for each seed point of an uneven net with this step."""
    rng = random.Random(seed)
    xs, ys = [p[0] for p in outline], [p[1] for p in outline]
    seeds, row, y = [], 0, min(ys) - step
    while y < max(ys) + step:
        x = min(xs) - step + (step / 2 if row % 2 else 0)
        while x < max(xs) + step:
            seeds.append((x + rng.uniform(-rough, rough) * step, y + rng.uniform(-rough, rough) * step))
            x += step
        y += step * 0.87
        row += 1
    cells = []
    for s in seeds:
        poly = list(outline)
        for q in seeds:
            if q is s or math.hypot(q[0] - s[0], q[1] - s[1]) > 3 * step:
                continue
            poly = half(poly, ((s[0] + q[0]) / 2, (s[1] + q[1]) / 2), (q[0] - s[0], q[1] - s[1]))
            if len(poly) < 3:
                break
        if len(poly) >= 3 and area(poly) > 0.02 * step * step:
            cells.append(poly)
    return cells


def area(poly):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1], strict=True))) / 2


def middle(poly):
    return sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly)


def shrink(poly, k):
    x, y = middle(poly)
    return [(x + k * (p[0] - x), y + k * (p[1] - y)) for p in poly]


def cut_corners(poly, t=0.2, times=1):
    """Each corner cut off: t is the part of the side that goes at each end. Between grains this leaves a pocket at each corner."""
    for _ in range(times):
        poly = [q for a, b in zip(poly, poly[1:] + poly[:1], strict=True)
                for q in ((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), (b[0] + t * (a[0] - b[0]), b[1] + t * (a[1] - b[1])))]
    return poly


def disc(x, y, r, n=72):
    return [(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def grain(c, poly, colour, share=0.5, width=0.8, layer=FILL):
    c.path(poly, closed=True, color=colour, width=width, fill=tint(colour, share), layer=layer)


def wet_rock(c, outline, step, seed, colour=OLIVINE, share=0.5, wet=0.2, other=None, part=0.25):
    """A rock with films of melt in its corners. other is the colour of a second mineral, part its part of the grains."""
    c.path(outline, closed=True, color=None, width=0, fill=tint(MELT, 0.1), layer=BACK)
    rng = random.Random(seed + 1)
    for poly in grains(outline, step, seed):
        grain(c, cut_corners(poly, wet) if wet else poly, other if other and rng.random() < part else colour, share)


def drops(c, points, r=0.07, layer=MAIN):
    for x, y in points:
        c.circle((x, y), r, fill=MELT, color=MELT, width=0.4, layer=layer)


# ------------------------------------------------------------------------------------------ tables
def table(c, x0, y1, widths, height, head, rows, colours=None, heading=0.62):
    """A table with its upper left corner at (x0, y1). A cell is a line or a list of lines. The first cell of a row can have a colour."""
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    heights = height if isinstance(height, (list, tuple)) else [height] * len(rows)
    y0 = y1 - heading - sum(heights)
    rect(c, x0, y1 - heading, xs[-1], y1, colour=None, width=0, fill=tint(GREY, 0.82), layer=BACK)
    for k, t in enumerate(head):
        words(c, (xs[k] + xs[k + 1]) / 2, y1 - heading / 2, t)
    y = y1 - heading
    for i, row in enumerate(rows):
        for k, t in enumerate(row):
            x = (xs[k] + xs[k + 1]) / 2
            if k == 0 and colours:
                rect(c, xs[0], y - heights[i], xs[1], y, colour=None, width=0, fill=tint(colours[i], 0.8), layer=BACK)
            words(c, x, y - heights[i] / 2, t)
        c.segment((x0, y), (xs[-1], y), color=GREY, width=0.7)
        y -= heights[i]
    rect(c, x0, y0, xs[-1], y1, colour=GREY, width=1.0)
    for x in xs[1:-1]:
        c.segment((x, y0), (x, y1), color=GREY, width=0.7)
    return y0


assert abs(LOWEST[1] - 1336.5) < 0.05 and abs(LOWEST[0] - 35.75) < 0.01
assert abs(lever(1350, 20)[0] - 0.693147409311) < 1e-9 and abs(liquidus(20) - 1366) < 1
assert abs(CROSSING - 66) < 1 and first_crystals(40) == 1420 and last_melt(40) == 1230
__all__ = ["CROSSING", "ENDS", "GARNET", "LOOP", "LOWEST", "MARK", "MEASURED_LOW", "OLIVINE", "PLAGIOCLASE", "PYROXENE", "WATER", "area", "cut_corners", "disc", "drops", "first_crystals",
           "grain", "grains", "half", "in_melt", "last_melt", "lever", "liquidus", "melting_map", "middle", "pressure", "rising", "shrink", "start_of_melting", "table", "wet_rock"]
