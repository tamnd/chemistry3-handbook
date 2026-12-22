"""Shared by the figures of F3, Chapter 5: the colours, the budget of the water in the cup, and drawing helpers.

The display of 50.7 g and the scatter of 0.097 g are simulated (Chapters 4 and 3). The limits of the marks are those of
the standard for syringes (Campino 2018), and the limits of the scale and of the temperature are guesses. The densities of
water are those of data/F3/nist-water-density. Each number that the text gives for them is checked here with an `assert`.
"""

import csv
import math
from math import sqrt
from pathlib import Path
from random import Random

from chb.figlib import tint

ROOT = Path(__file__).resolve().parents[2]

# The colours of the chapter. All have 4:1 or more on white.
READ = "#4C7391"         # a reading, and a line of a budget, grey-blue
MEAN = "#B3471B"         # the line that rules, red-brown
SPREAD = "#5B3E8C"       # the total, and one standard uncertainty, violet
LATER = "#8A5A00"        # a second case, brown

with (ROOT / "data/F3/nist-water-density/extract/density-40.csv").open(encoding="utf-8") as _f:
    WATER = {int(r["t_C"]): float(r["density_kg_m3"]) / 1000 for r in csv.DictReader(_f)}       # g/mL


def total(lines):
    """The root of the sum of the squares."""
    return sqrt(sum(u * u for u in lines))


DISPLAY, VOLUME = 50.7, 50.0
AIR = (1 - 1.2 / 8000) / (1 - 1.2 / 998.2)
DENSITY = DISPLAY / VOLUME * AIR
assert (f"{AIR:.5f}", f"{DENSITY:.3f}", f"{100 * (DENSITY / WATER[20] - 1):.1f}") == ("1.00105", "1.015", "1.7")

# The budget, in percent of the density.
BUDGET = {"marks": 4 / sqrt(3), "scale": 2 / sqrt(3), "hand": 100 * 0.097 * sqrt(5) / DISPLAY,
          "steps": 100 * sqrt(2) * 0.1 / sqrt(12) / DISPLAY, "temperature": 100 * (WATER[17] - WATER[23]) / 2 / WATER[20] / sqrt(3)}
TOTAL = total(BUDGET.values())
SHARE = {k: 100 * u * u / TOTAL ** 2 for k, u in BUDGET.items()}
assert [f"{u:.2f}" for u in BUDGET.values()] == ["2.31", "1.15", "0.43", "0.08", "0.04"] and f"{TOTAL:.2f}" == "2.62"
assert f"{TOTAL ** 2:.2f} {TOTAL * DENSITY / 100:.3f} {sum(BUDGET.values()):.1f}" == "6.86 0.027 4.0"
assert [f"{s:.0f}" for s in SHARE.values()] == ["78", "19", "3", "0", "0"] and f"{SHARE['steps']:.1f}" == "0.1"
assert DENSITY - WATER[20] < TOTAL * DENSITY / 100
for _k, _t in {"marks": "4.78", "scale": "3.30", "hand": "2.72", "steps": "2.62", "temperature": "2.62"}.items():
    assert f"{total({**BUDGET, _k: 2 * BUDGET[_k]}.values()):.2f}" == _t, _k
assert f"{total({**BUDGET, 'hand': 0}.values()):.2f} {total({**BUDGET, 'marks': 0}.values()):.2f}" == "2.58 1.23"

R = 0.75                                               # the radius of the barrel of a syringe of 10 mL, in cm
CM = 1 / (math.pi * R * R)                             # the length of 1 mL in the barrel, in cm


def syringe(c, x, y, d, volume, k=1.0, bubble=0.0):
    """A syringe whose barrel ends at the tip (x, y); d = 1 has the tip above, d = -1 below. The plunger is at volume,
    and k is the size of the drawing. bubble is the radius in cm of a bubble of air at the plunger."""
    long = 11.5 * CM

    def p(u, v):                                       # u across, v along the barrel, away from the tip
        return (x + k * u, y - d * k * v)

    water = tint(READ, 0.6)
    if volume:
        c.polygon([p(-R, 0), p(R, 0), p(R, volume * CM), p(-R, volume * CM)], color=None, fill=water)
        c.polygon([p(-0.2, 0.02), p(0.2, 0.02), p(0.2, -0.85), p(-0.2, -0.85)], color=None, fill=water)
    v = volume * CM
    if bubble:
        c.circle(p(0.3, v - bubble), k * bubble, color="ink", width=0.7, fill="white")
    c.polygon([p(-R, v), p(R, v), p(R, v + 0.45), p(-R, v + 0.45)], color=None, fill="muted")
    c.polygon([p(-0.22, v + 0.45), p(0.22, v + 0.45), p(0.22, v + long + 0.5), p(-0.22, v + long + 0.5)], width=0.7, fill="white")
    c.segment(p(-0.9, v + long + 0.5), p(0.9, v + long + 0.5), width=1.6)
    c.path([p(-R, long), p(-R, 0), p(-0.2, 0), p(-0.2, -0.9), p(0.2, -0.9), p(0.2, 0), p(R, 0), p(R, long)], width=0.9)
    c.segment(p(-1.3, long), p(1.3, long), width=1.3)
    for j in range(11):
        c.segment(p(R, j * CM), p(R - (0.6 if j % 5 == 0 else 0.35), j * CM), width=0.5)


def cup(c, x, y, w=5.0, h=5.0, level=0.55):
    """A cup with water; (x, y) is the middle of its floor and w its lower width."""
    def side(t):
        return w / 2 + 0.12 * w * t
    c.polygon([(x - side(0), y), (x + side(0), y), (x + side(level), y + level * h), (x - side(level), y + level * h)], color=None,
              fill=tint(READ, 0.6))
    c.path([(x - side(1), y + h), (x - side(0), y), (x + side(0), y), (x + side(1), y + h)], width=1.0)


def reach(c, a, b, y, color=SPREAD, cap=0.12, width=1.6):
    """A range from a to b at the height y, with a small stroke at each end. The points are in the units of the canvas."""
    c.segment((a, y), (b, y), color=color, width=width)
    for x in (a, b):
        c.segment((x, y - cap), (x, y + cap), color=color, width=width)


def rows(c, lines, unit, dy=1.0, h=0.62, gap=0.2, digits=2, after=r"\%"):
    """Horizontal bars, one below the other. lines has (name, value, colour, text or None); unit is the length of 1."""
    for i, (name, value, colour, words) in enumerate(lines):
        y = -dy * i
        c.polygon([(0, y - h / 2), (value * unit, y - h / 2), (value * unit, y + h / 2), (0, y + h / 2)], color=colour, width=0.8,
                  fill=tint(colour, 0.65))
        c.text((-gap, y), name, pos="left", gap=0)
        c.text((value * unit + gap, y), words or f"{value:.{digits}f}{after}", pos="right", gap=0, color=colour)


def between(c, f, ys, x0, x1, width=0.6):
    """Light helper lines at the given heights of the frame f."""
    for y in ys:
        c.segment(f(x0, y), f(x1, y), color="light", width=width)


# The second half of the chapter: an afternoon with the budget. The displays are simulated with fixed starts.
COINS, COINS_SHOWN = 75.21, 76.3                       # ten coins of one euro (Section 3.6), and the display of a scale with the factor 1.015
FACTOR = COINS_SHOWN / COINS
assert f"{FACTOR:.4f} {round(1.015 * COINS, 1)}" == "1.0145 76.3"
COIN_LINE = 100 * sqrt(10 * 0.033 ** 2 + 2 * 0.1 ** 2 / 12) / COINS
AFTER = {**BUDGET, "scale": COIN_LINE}
assert f"{COIN_LINE:.2f} {total(AFTER.values()):.2f} {DENSITY / FACTOR:.3f}" == "0.15 2.36 1.001"
assert f"{total(AFTER.values()) * DENSITY / FACTOR / 100:.3f}" == "0.024"
_TEN = 2 * DISPLAY                                     # ten fills in one cup, one of each syringe
CHANGES = (("temperature to 0.3 °C", 5, {**BUDGET, "temperature": 0.003}, "2.62"),
           ("20 fills", 15, {**BUDGET, "hand": BUDGET["hand"] / 2, "steps": BUDGET["steps"] / 4}, "2.59"),
           ("ten coins", 10, AFTER, "2.36"),
           ("better balance", 60, {**BUDGET, "scale": BUDGET["scale"] / 10}, "2.35"),
           ("ten syringes", 60, {**BUDGET, "marks": BUDGET["marks"] / sqrt(10), "hand": 100 * 0.097 * sqrt(10) / _TEN,
                                 "steps": BUDGET["steps"] / 2}, "1.40"))
for _n, _, _b, _t in CHANGES:
    assert f"{total(_b.values()):.2f}" == _t, _n

_g = Random(1)
SALT_TRUE = 1.02827 + (50 / 58.44 / 0.95 - 0.75) / 0.25 * (1.03783 - 1.02827)      # Pitzer 1984, Table A-15, 20 °C
SALT_SHOWN = round(1.015 * sum(9.97 * SALT_TRUE / WATER[20] + _g.gauss(0, 0.10) for _ in range(5)), 1)
ONE_CUP = total((BUDGET["hand"], BUDGET["steps"]))
RATIO_LINE = sqrt(2) * ONE_CUP
SALT = SALT_SHOWN / DISPLAY * WATER[20]
assert f"{SALT_TRUE:.4f} {SALT_SHOWN} {ONE_CUP:.2f} {RATIO_LINE:.2f} {SALT:.3f} {SALT * RATIO_LINE / 100:.3f}" == "1.0340 52.5 0.44 0.62 1.034 0.006"

# The jug of the home lab: ±10 mL and ±1 mm in a width of 10 cm, 500 mL.
MILLIMETRE = math.pi * 25 * 0.1
JUG = {"mark": 2 / sqrt(3), "eye": 100 * MILLIMETRE / 500 / sqrt(3), "scale": 2 / sqrt(3), "steps": 100 * sqrt(2 / 12) / 497,
       "temperature": BUDGET["temperature"]}
assert [f"{u:.2f}" for u in JUG.values()] == ["1.15", "0.91", "1.15", "0.08", "0.04"] and f"{MILLIMETRE:.1f}" == "7.9"
CHANGING = total((JUG["eye"], JUG["steps"]))
STAYING = total((JUG["mark"], JUG["scale"], JUG["temperature"]))
JUG_TEN = total((CHANGING / sqrt(10), STAYING))
assert f"{total(JUG.values()):.2f} {JUG_TEN:.2f} {CHANGING:.2f} {5 * CHANGING:.1f}" == "1.87 1.66 0.91 4.6"
_g = Random(1)
JUG_WATER = [round(1.015 * (496 + _g.gauss(0, 4.2)) * 0.9982 / 1.00105) for _ in range(10)]
JUG_SALT = [round(1.015 * (496 + _g.gauss(0, 4.2)) * 1.0340 / 1.00105) for _ in range(5)]
assert JUG_WATER == [507, 508, 502, 499, 497, 502, 498, 496, 503, 503] and JUG_SALT == [522, 516, 520, 520, 513]
MEAN_WATER, MEAN_SALT = sum(JUG_WATER) / 10, sum(JUG_SALT) / 5
RHO_WATER, RHO_SALT = MEAN_WATER / 500 * AIR, MEAN_SALT / 500 * AIR
RHO_RATIO = MEAN_SALT / MEAN_WATER * WATER[20]
U_RATIO = CHANGING * sqrt(1 / 10 + 1 / 5)
assert f"{MEAN_WATER:.1f} {MEAN_SALT:.1f} {RHO_WATER:.3f} {RHO_SALT:.3f} {RHO_RATIO:.3f} {U_RATIO:.2f}" == "501.5 518.2 1.004 1.037 1.031 0.50"
JUG_SALT_ALONE = total((CHANGING / sqrt(5), STAYING))
assert f"{JUG_TEN * RHO_WATER / 100:.3f} {JUG_SALT_ALONE * RHO_SALT / 100:.3f} {U_RATIO * RHO_RATIO / 100:.3f}" == "0.017 0.017 0.005"


def bar(c, x, y, long, h, colour, full=False):
    """A horizontal bar from x to x + long around the height y."""
    c.polygon([(x, y - h / 2), (x + long, y - h / 2), (x + long, y + h / 2), (x, y + h / 2)], color=colour, width=0.8,
              fill=colour if full else tint(colour, 0.65))


def across(c, f, lo, hi, ticks, form, name, y=0.0, dy=0.12, down=0.45, below=1.05):
    """A horizontal axis at the height y of the frame f, with ticks and a name, drawn by hand."""
    c.segment(f(lo, y), f(hi, y), width=0.7)
    for t in ticks:
        c.segment(f(t, y), f(t, y - dy), width=0.6)
        c.text(f(t, y - down), form.format(t).replace("-", "−"), size="footnotesize", pos="center")
    c.text(f((lo + hi) / 2, y - below), name, pos="center")


def held(c, f, x, u, y, colour, cap=0.1, r=2.8, width=1.5):
    """A result x with the range ±u at the height y of the frame f."""
    c.segment(f(x - u, y), f(x + u, y), color=colour, width=width)
    for s in (-1, 1):
        c.segment(f(x + s * u, y - cap), f(x + s * u, y + cap), color=colour, width=width)
    c.point(f(x, y), color=colour, r=r)
