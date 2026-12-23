"""A1, Chapter 8, fig:rdx-river. Oxygen along an invented river. What is missing grows by the bacteria, which follow the food, and shrinks by the air:
D(t) = k r L (e^(-kt) - e^(-rt)) / (r - k) + D0 e^(-rt), the simple model of using up and taking in."""

import numpy as np
from _a1_08 import ANALYTE, STRUT, TITRANT, WRONG, graph, page

from chb.figlib import FULL, figure

H = 2.6
FULLNESS, BEFORE = 9.1, 8.6           # mg/L: the saturation at 20 °C, and the river above the town
USE, TAKE, FOOD, SPEED = 0.35, 0.70, 21.0, 22.0       # a day, a day, mg/L of oxygen that the drains will need, km a day


def level(km):
    t = np.asarray(km, float) / SPEED
    lack = USE * FOOD / (TAKE - USE) * (np.exp(-USE * t) - np.exp(-TAKE * t)) + (FULLNESS - BEFORE) * np.exp(-TAKE * t)
    return FULLNESS - lack


KM = np.linspace(0, 200, 801)
LOW = KM[int(np.argmin(level(KM)))]
assert 38 < LOW < 48 and 3.2 < level(LOW) < 4.2
# the slope of the model at one place, taken from the curve itself: food is used, air comes in
S, D = LOW / 2 / SPEED, 1e-4
assert abs((level(SPEED * (S + D)) - level(SPEED * (S - D))) / (2 * D) - (TAKE * (FULLNESS - level(SPEED * S)) - USE * FOOD * np.exp(-USE * S))) < 1e-3


@figure("a1-08-river-below-a-town", size=(FULL, H), aspect="auto", kind="graph",
        alt="The oxygen of an invented river against the distance. It is flat at 8.6 milligrams in a litre above the town, falls below the town to under 4 at "
            "about 40 kilometres, and climbs back slowly over more than 100 kilometres.")
def river(c):
    page(c, FULL, H)
    f = graph(c, (-30, 205), (0, 10.5), (1.2, 1.15, 12.9, 5.7), "distance below the town, km", "oxygen, mg/L", range(0, 201, 25), range(0, 11, 2))
    c.segment(f(-30, FULLNESS), f(204, FULLNESS), color="muted", width=0.9, dash="dashed")
    c.text(f(202, FULLNESS), STRUT + "saturation", pos="above left", color="mutedtext", gap=3)
    ys = level(KM)
    c.polygon([f(-30, 0), f(-30, BEFORE), *f.pts(KM, ys), f(200, 0)], fill="#E3EDFB", color=None, layer=0)
    c.path([f(-30, BEFORE), f(0, BEFORE), *f.pts(KM, ys)], color=ANALYTE, width=2.0)
    for k, tall in enumerate((0.36, 0.6, 0.44, 0.3)):               # the houses of the town
        x = f(0, 0)[0] - 0.62 + 0.31 * k
        c.polygon([(x, 1.15), (x + 0.27, 1.15), (x + 0.27, 1.15 + tall), (x + 0.135, 1.32 + tall), (x, 1.15 + tall)], fill="#D9C7B0", color=TITRANT, width=0.7)
    c.text(f(0, 1.75), STRUT + "town and drain", pos="right", color=TITRANT)
    c.circle(f(LOW, level(LOW)), 0.1, n=24, fill=WRONG, color="white", width=0.7)
    c.text(f(LOW, level(LOW)), STRUT + "lowest point", pos="below", color=WRONG, gap=5)
    c.text(f(9, 7.9), STRUT + "bacteria use it up", pos="right", color="mutedtext")
    c.text(f(100, 5.0), STRUT + "air brings new oxygen", pos="right", color="mutedtext")
