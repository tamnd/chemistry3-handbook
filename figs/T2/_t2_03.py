"""Shared by the figures of T2, Chapter 3: a wall of layers with its temperatures, two bodies that touch, the loss of a pipe with a
coat, the wave of the day and of the year in the ground, a hand, a thermometer, and a cup with socks.

Each number is computed here from the constants of _t2_numbers.py, and an `assert` compares it with the text.
"""

import math

from _t2 import GREY, HEAT, MOLECULES, MOMENTUM, RIGHT, STILL, SUGAR, WATER, WRONG, cross, flux, hatch, hook, page, says, words
from _t2_01 import graph, rect, ten, under
from _t2_numbers import CONDUCTIVITY, DAY, YEAR
from _t2_numbers import WATER as FLUID

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure, tint

COLD = "#1F6FB8"                                                    # the cold end of a scale, and cold water
SKIN, STEEL, WOOD, BRICK, CLOTH = "#B7794F", "#6B7B8C", "#A9743A", "#A8503A", "#7C6BA8"
LAM = CONDUCTIVITY
AIR_IN, AIR_OUT = 1 / 8, 1 / 25                                     # m2 K/W, the thin layers of air at a wall


# ---------------------------------------------------------------------------------------------- layers in a row
def falls(parts, hot, cold):
    """The flux through layers in a row, and the temperature at each boundary from the hot end to the cold end."""
    j = (hot - cold) / sum(parts)
    out = [hot]
    for r in parts:
        out.append(out[-1] - j * r)
    return j, out


ONE = (AIR_IN, 0.004 / LAM["glass"], AIR_OUT)
TWO = (AIR_IN, 0.004, 0.18, 0.004, AIR_OUT)
WOOL_OUT = (AIR_IN, 0.25 / LAM["brick"], 0.10 / LAM["mineral wool"], AIR_OUT)
WOOL_IN = (AIR_IN, 0.10 / LAM["mineral wool"], 0.25 / LAM["brick"], AIR_OUT)
assert [round(falls(p, 20, 0)[0]) for p in (ONE, TWO)] == [118, 57] and round(falls(WOOL_OUT, 20, 0)[0], 1) == 6.6
assert round(falls(ONE, 20, 0)[1][1], 1) == 5.2 and round(falls(TWO, 20, 0)[1][1], 1) == 12.9
assert round(falls(WOOL_OUT, 20, 0)[1][2]) == 17 and round(falls(WOOL_IN, 20, 0)[1][2], 1) == 2.6


def oven(cm):
    """The temperature of the outer face of an oven of 200 °C with so many centimetres of hot wool (0.05 W/(m K))."""
    return falls((cm / 100 / 0.05, 0.1), 200, 20)[1][1]


assert [round(oven(d)) for d in (2, 5, 10, 20)] == [56, 36, 29, 24]

# ---------------------------------------------------------------------------------------------- two bodies that touch
HOLDS = {"aluminium": 24, "steel": 8.0, "glass": 1.7, "water": 1.6, "wood": 0.52, "wool cloth": 0.07}        # kJ/(m2 K s^0.5)
E_SKIN, SPREAD = 1.0, {"skin": 1.4e-7, "steel": 4.0e-6}                                                        # m2/s


def boundary(thing, warm=33.0, cold=20.0):
    return (E_SKIN * warm + HOLDS[thing] * cold) / (E_SKIN + HOLDS[thing])


assert [round(boundary(k), 1) for k in HOLDS] == [20.5, 21.4, 24.8, 25.0, 28.6, 32.1]
assert round(boundary("steel", 33, 80)) == 75 and round(boundary("wood", 33, 80)) == 49


def beside(depth, seconds, body, start, wall):
    """The temperature at a depth (m) in a thick body of the temperature `start` whose face is held at `wall`."""
    return wall + (start - wall) * math.erf(depth / math.sqrt(4 * SPREAD.get(body, 5e-7) * seconds))


# ---------------------------------------------------------------------------------------------- round a pipe
def pipe(coat, radius=0.03, lam=0.04, h=10.0, warmer=100.0):
    """The loss in W of one metre of a pipe with a coat (m)."""
    r = radius + coat
    return 2 * math.pi * warmer / (math.log(r / radius) / lam + 1 / (h * r))


assert [round(pipe(d / 100)) for d in (0, 1, 2, 5, 10, 20)] == [188, 65, 43, 24, 17, 12]
assert [round(pipe(d / 1000, 0.001, 0.04, 10, 40), 2) for d in (0, 3)] == [2.51, 4.21]


# ---------------------------------------------------------------------------------------------- the ground
A_GROUND = 5e-7                                                    # m2/s


def goes(period, a=A_GROUND):
    """The depth in which the swing has fallen to 37 %."""
    return math.sqrt(a * period / math.pi)


assert round(100 * goes(DAY)) == 12 and round(goes(YEAR), 1) == 2.2


def ground(z, turn):
    """The change from the mean, with 1 for the largest at the surface; z in depths of `goes`, `turn` from 0 to 1 is the part of the
    period after the warmest time at the surface."""
    return math.exp(-z) * math.cos(2 * math.pi * turn - z)


# ---------------------------------------------------------------------------------------------- the cup in socks
def cup_later(socks, start, seconds=1800.0, room=20.0):
    """250 g of water in a cup with 0.022 m2 of surface; each sock is 0.04 m2 K/W, the air 0.1 m2 K/W."""
    return room + (start - room) * math.exp(-0.022 * seconds / ((0.1 + 0.04 * socks) * 0.25 * FLUID["cp"]))


assert [round(cup_later(n, t), 1) for t in (45, 10) for n in (0, 2)] == [37.1, 40.3, 13.2, 11.9]


# ---------------------------------------------------------------------------------------------- things to draw
def hand(c, x, y, s=1.0, side=1):
    """A hand from the side that lies flat on an upright face at x; the fingers point up, y is the middle of the palm. The arm goes to
    the right for side=1."""
    pts = [(0.0, 0.0), (0.0, 1.35), (0.07, 1.5), (0.2, 1.48), (0.26, 1.3), (0.28, 0.5), (0.42, 0.75), (0.55, 0.92), (0.68, 0.86), (0.66, 0.66),
           (0.52, 0.3), (0.55, -0.15), (0.75, -0.42), (2.0, -0.85), (2.0, -1.6), (0.7, -1.2), (0.2, -0.85), (0.02, -0.45)]
    c.path([(x + side * s * a, y + s * b) for a, b in pts], closed=True, fill=tint(SKIN, 0.6), color=SKIN, width=1.2, layer=MAIN, smooth=True)


def thermometer(c, x, y, h, share, word="", colour=HEAT, r=0.17, pos="right"):
    """An upright thermometer with its bulb at (x, y); `share` from 0 to 1 is the height of the thread."""
    top = y + h
    c.rounded_rect(x - 0.1, y, x + 0.1, top, 0.09, color=GREY, width=0.9, fill="#FFFFFF", layer=MAIN)
    c.segment((x, y), (x, y + r + share * (h - r - 0.15)), color=colour, width=2.4, layer=MARK)
    c.circle((x, y), r, fill=colour, color=GREY, width=0.8, layer=MARK)
    if word:
        words(c, x + (0.2 if pos == "right" else -0.2), y + r + share * (h - r - 0.15), word, pos=pos)


def atom(c, x, y, r, shake=0.0, colour=GREY, k=0.7):
    """An atom, with small arcs on both sides that say how hard it shakes (0 to 1)."""
    c.circle((x, y), r, fill=tint(colour, k), color=colour, width=0.9, layer=MAIN)
    for i in range(round(3 * shake)):
        d = r + 0.09 + 0.1 * i
        for turn in (0, 180):
            c.arc((x, y), d, turn - 32, turn + 32, color=HEAT, width=1.0)


def cup(c, x, y, w, h, water, socks=0, level=0.78, paper=True):
    """A plastic cup with its left foot at (x, y), water of the colour `water`, a number of socks and a loose sheet of paper."""
    t = 0.16
    for i in range(socks, 0, -1):
        d = t * i
        rect(c, x - d, y - 0.0, x + w + d, y + h - 0.08 - 0.06 * i, colour=CLOTH, fill=CLOTH, k=0.82 - 0.1 * (i % 2), width=0.9, layer=BACK)
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="#FFFFFF", color=None, width=0, layer=BACK)
    c.polygon([(x, y), (x + w, y), (x + w, y + level * h), (x, y + level * h)], fill=tint(water, 0.72), color=None, width=0, layer=BACK)
    c.segment((x, y + level * h), (x + w, y + level * h), color=water, width=0.9)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color=GREY, width=1.5)
    if paper:
        c.path([(x - 0.3, y + h + 0.06), (x + 0.3 * w, y + h + 0.1), (x + 0.7 * w, y + h + 0.06), (x + w + 0.3, y + h + 0.12)], color="ink", width=1.6)


def degrees(t, digits=0):
    return f"{t:.{digits}f} °C"


__all__ = ["AIR_IN", "AIR_OUT", "A_GROUND", "BACK", "BRICK", "CLOTH", "COLD", "DAY", "E_SKIN", "FILL", "FLUID", "FULL", "GREY", "HEAT", "HOLDS", "LAM", "MAIN",
           "MARK", "MOLECULES", "MOMENTUM", "ONE", "RIGHT", "SKIN", "STEEL", "STILL", "SUGAR", "TWO", "WATER", "WOOD", "WOOL_IN", "WOOL_OUT", "WRONG",
           "YEAR", "atom", "beside", "boundary", "cross", "cup", "cup_later", "degrees", "falls", "figure", "flux", "goes", "graph", "ground", "hand",
           "hatch", "hook", "math", "oven", "page", "pipe", "rect", "says", "ten", "thermometer", "tint", "under", "words"]
