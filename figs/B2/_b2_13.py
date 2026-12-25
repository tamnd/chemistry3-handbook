"""Shared by the figures of B2, Chapter 13: words, graphs, walls with a gap, enzymes with a second place, the sugar and the pyruvate of the
sketches, and the numbers of the row of gates, of the store of ATP and of the two roads in one liver.

    wall(c, 4.0, 1.0, 4.0, 0.35)             # a wall at x = 4 from y = 1 to y = 4 with a gap of 0.35 in its middle
    j = flux(12, 3, 3)                       # the row of gates of the text, with the start at 180
    t, d, m = store(1.67)                    # ATP, ADP and AMP in mmol/L when 1.67 of ATP is left
"""

import csv
import math
import random
from pathlib import Path

from _b2 import CARBON, GIBBS, GREY, PHOSPHATE, RIGHT, STRUT, WRONG, page, tint

from chb.figlib import MARK
from chb.figlib import physics as ph
from chb.figlib.tikz import FILL

DATA = Path(__file__).resolve().parents[2] / "data/B2"
DOWN, UP, GATE, SWEET = "#B45309", "#1D4ED8", GIBBS, "#FBBF24"      # the way down, the way up, a gate, sugar
CLOSED = "#BE123C"
ENZYME = "#0E7490"


# ------------------------------------------------------------------------------------------ words and frames
def words(c, x, y, text, colour="ink", pos="center", **kw):
    """Words on one line at (x, y); a text that starts with $ is math."""
    kw.setdefault("gap", 0)
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.94, width=0.8, dash="solid"):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, k), color=colour, width=width, layer=FILL, dash=dash)


def graph(c, xr, yr, box, xt, yt, x="", y="", xl=None, yl=None, down=0.8, up=0.3, grid=True):
    """A frame with axes and the names of both. xl and yl are the words at the ticks."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid)
    x0, y0, x1, y1 = box
    if x:
        words(c, (x0 + x1) / 2, y0 - down, x)
    if y:
        words(c, x0 - 0.1, y1 + up, y, pos="above right")
    return f


def curve(c, f, g, a, b, colour, n=120, width=1.7, **kw):
    c.path([f(a + (b - a) * k / n, g(a + (b - a) * k / n)) for k in range(n + 1)], color=colour, width=width, **kw)


def dot(c, p, colour="ink", r=0.09):
    c.circle(p, r, fill=colour, color="white", width=0.5, layer=MARK)


def bend(c, pts, colour="ink", width=1.1, n=24, head=True, dash="solid"):
    """A smooth way through a Bezier curve of three or four points, with a head at its end."""
    m = len(pts) - 1
    way = []
    for k in range(n + 1):
        t = k / n
        w = [math.comb(m, i) * t ** i * (1 - t) ** (m - i) for i in range(m + 1)]
        way.append((sum(a * p[0] for a, p in zip(w, pts, strict=True)), sum(a * p[1] for a, p in zip(w, pts, strict=True))))
    if head:
        c.path(way[:-2], color=colour, width=width, dash=dash)
        c.arrow(way[-3], way[-1], color=colour, width=width)
    else:
        c.path(way, color=colour, width=width, dash=dash)


# ------------------------------------------------------------------------------------------ the parts of the sketches
def wall(c, x, y0, y1, gap, colour=GATE, width=3.0):
    """A wall seen from above, with a gap in its middle: a gate."""
    m = (y0 + y1) / 2
    c.segment((x, y0), (x, m - gap / 2), color=colour, width=width)
    c.segment((x, m + gap / 2), (x, y1), color=colour, width=width)


def balls(c, x0, y0, x1, y1, n, seed, r=0.13, colour=DOWN):
    """n balls by chance in a field, none on another one."""
    dice, got = random.Random(seed), []
    tries = 0
    while len(got) < n:
        p = (dice.uniform(x0 + r, x1 - r), dice.uniform(y0 + r, y1 - r))
        if all(math.dist(p, q) > 2.15 * r for q in got):
            got.append(p)
        tries += 1
        if tries > 200000:
            raise ValueError("no room for the balls")
    for p in got:
        c.circle(p, r, fill=tint(colour, 0.35), color=colour, width=0.7)


def sugar(c, x, y, r=0.24, p=0):
    """Glucose as a full hexagon; p phosphates sit on it."""
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], fill=SWEET, color=CARBON, width=1.1)
    for k in range(p):
        c.circle((x + (1.45 if k == 0 else -1.45) * r, y), 0.4 * r, fill=PHOSPHATE, color=PHOSPHATE, width=0.6)


def half(c, x, y, r=0.24):
    """Pyruvate as half a hexagon: three carbon atoms."""
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y - 0.4 * r + r * math.sin(math.radians(60 * k))) for k in range(4)], fill=SWEET, color=CARBON, width=1.1)


def enzyme(c, x, y, r, guest=False, second=None, colour=ENZYME, ink=PHOSPHATE):
    """An enzyme as a round body with its working place, a notch on the left, and a second place, a notch on top. second is None (no second
    place), False (empty) or True (taken)."""
    pts = []
    for a in range(0, 361, 5):
        t = math.radians(a)
        q = r
        if abs(a - 180) < 24:
            q = r * 0.62
        if second is not None and abs(a - 90) < 20:
            q = r * 0.7
        pts.append((x + 1.15 * q * math.cos(t), y + q * math.sin(t)))
    c.polygon(pts, fill=tint(colour, 0.8), color=colour, width=1.3)
    if guest:
        sugar(c, x - 1.02 * r, y, 0.27 * r)
    if second:
        c.circle((x, y + 0.92 * r), 0.2 * r, fill=ink, color=ink, width=0.8)


def blunt(c, p, q, colour=CLOSED, width=1.8, s=0.2):
    """A line with a blunt end at q: it closes."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    c.segment(p, q, color=colour, width=width)
    c.segment((q[0] - s * u[1], q[1] + s * u[0]), (q[0] + s * u[1], q[1] - s * u[0]), color=colour, width=width + 0.4)


# ------------------------------------------------------------------------------------------ the numbers
START = 180.0


def flux(*r, start=START):
    return start / sum(r)


def control(*r):
    return [x / sum(r) for x in r]


assert (flux(12, 3, 3), flux(6, 3, 3), round(flux(12, 1.5, 3), 1), round(flux(1.2, 3, 3), 1)) == (10, 15, 10.9, 25)
assert [round(x, 2) for x in control(12, 3, 3)] == [0.67, 0.17, 0.17] and control(6, 3, 3) == [0.5, 0.25, 0.25]


def levels(*r, start=START):
    """The amounts before, between and behind the gates."""
    j, out = flux(*r, start=start), [start]
    for x in r:
        out.append(out[-1] - j * x)
    return [round(v, 6) for v in out]


assert levels(12, 3, 3) == [180, 60, 30, 0] and levels(12, 12, 3) == [180, 100, 20, 0]

STORE = 2.00                                 # ATP + ADP + AMP of the red blood cell, mmol/L


def store(t, n=STORE):
    """ATP, ADP and AMP for t mmol/L of ATP, when ATP x AMP = ADP^2 and the store is n."""
    d = (-1 + math.sqrt(1 + 4 * (n - t) / t)) * t / 2
    return t, d, d * d / t


_a, _b = store(1.85), store(1.672)
assert abs(_a[1] - 0.14) < 0.001 and abs(_a[2] - 0.0105) < 2e-4 and abs(_b[1] / _a[1] - 2) < 0.02 and abs(_b[2] / _a[2] - 4.4) < 0.1

# the two roads in one liver, kJ/mol for one glucose, from data/B2/liver-start-values
RT = 8.314462618e-3 * 310.15


def roads():
    with open(DATA / "liver-start-values/extract/concentrations.csv", newline="", encoding="utf-8") as f:
        a = {r["substance"]: float(r["mmol_per_L"]) / 1000 for r in csv.DictReader(f)}

    def g(standard, out, into):
        return standard + RT * math.log(math.prod(a[x] for x in out) / math.prod(a[x] for x in into))

    f6, fb, pep, pyr = "fructose 6-phosphate", "fructose 1,6-bisphosphate", "phosphoenolpyruvate", "pyruvate"
    atp, gtp = g(-30.5, ("ADP", "phosphate"), ("ATP",)), g(-30.5, ("GDP", "phosphate"), ("GTP",))
    one, three = g(-16.7, ("glucose 6-phosphate", "ADP"), ("glucose", "ATP")), g(-14.2, (fb, "ADP"), (f6, "ATP"))
    ten = 2 * g(-31.7, (pyr, "ATP"), (pep, "ADP"))
    all_ = g(-74.0, (pyr,) * 2 + ("ATP",) * 2 + ("NADH",) * 2, ("glucose",) + ("ADP",) * 2 + ("phosphate",) * 2 + ("NAD+",) * 2)
    shared = all_ - one - three - ten
    down = {"top": one, "middle": three, "bottom": ten, "shared": shared, "all": all_}
    up = {"top": atp - one, "middle": atp - three, "bottom": 2 * gtp - ten, "shared": -shared, "all": 2 * atp + 2 * gtp - all_}
    return {k: round(v, 1) for k, v in down.items()}, {k: round(v, 1) for k, v in up.items()}


WAY_DOWN, WAY_UP = roads()
assert WAY_DOWN == {"top": -29.5, "middle": -19.8, "bottom": -59.0, "shared": -5.3, "all": -113.7}
assert WAY_UP == {"top": -17.8, "middle": -27.6, "bottom": -34.8, "shared": 5.3, "all": -74.9}

__all__ = ["CARBON", "CLOSED", "DATA", "DOWN", "ENZYME", "GATE", "GIBBS", "GREY", "MARK", "PHOSPHATE", "RIGHT", "RT", "START", "STORE", "STRUT", "SWEET", "UP",
           "WAY_DOWN", "WAY_UP", "WRONG", "balls", "bend", "blunt", "control", "curve", "dot", "enzyme", "flux", "graph", "half", "levels", "lines", "page",
           "panel", "store", "sugar", "tint", "wall", "words"]
