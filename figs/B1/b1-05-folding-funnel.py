"""B1, Chapter 5, fig:fld-funnel. A funnel for folding: a surface drawn as a net, with ways down and a pit at the side. Not measured."""

import math

import numpy as np
from _b1 import PROTEIN, STRUT, page, tint
from _b1_05 import HOT, SMALL, ball, beads, opened
from chb.figlib import FULL, figure

X, Y, A, B, H = 6.6, 1.15, 3.9, 0.85, 4.6                 # middle of the floor, half axes of the rim and height, in cm
PIT = (math.radians(48), 0.62)                            # direction and distance of the pit


def on(t, r):
    """The place on the page of a point of the surface: direction t, distance r from the axis (1 at the rim)."""
    x, y = r * math.cos(t), r * math.sin(t)
    z = H * r ** 0.62
    return X + A * x, Y + z + B * y


@figure("b1-05-folding-funnel", size=(FULL, 3.4), kind="drawing",
        alt="A funnel drawn as a net of lines, wide at the top and narrow at the floor. Four lines with arrows start at different places of the back rim and come down on ways of their own. Three reach the floor. One ends in a pit, a small orange cup in the right wall. "
            "Beside the rim stands a loose chain of beads, beside the floor the folded ball, beside the pit a chain that is half folded. An arrow at the left says that the energy goes down.")
def draw(c):
    page(c, FULL, 3.4)
    full = np.linspace(0, 2 * math.pi, 97)
    edge = [on(t, 1) for t in np.linspace(0, math.pi, 49)]
    side = [on(math.pi, r) for r in np.linspace(1, 0.05, 40)] + [on(0, r) for r in np.linspace(0.05, 1, 40)]
    c.polygon(edge + side, fill=tint(PROTEIN, 0.9), color=None)
    c.polygon([on(t, 1) for t in full], fill=tint(PROTEIN, 0.82), color=None)
    for r in (1, 0.85, 0.7, 0.55, 0.42, 0.3, 0.2, 0.12, 0.05):
        c.path([on(t, r) for t in full], color=PROTEIN if r == 1 else tint(PROTEIN, 0.45), width=1.4 if r == 1 else 0.6)
    for t in np.linspace(0, 2 * math.pi, 25)[:-1]:
        c.path([on(t, r) for r in np.linspace(1, 0.05, 50)], color=tint(PROTEIN, 0.45), width=0.6)
    px, py = on(*PIT)
    down = np.linspace(math.pi, 2 * math.pi, 40)
    c.polygon([(px + 0.42 * math.cos(t), py + 0.75 * math.sin(t)) for t in down], fill=tint(HOT, 0.6), color=HOT, width=1.0)
    c.polygon([(px + 0.42 * math.cos(t), py + 0.13 * math.sin(t)) for t in full], fill=tint(HOT, 0.8), color=HOT, width=1.0)
    s = np.linspace(0, 1, 60)
    for start, swing, colour in ((174, 16, "#083B3B"), (133, -16, "#083B3B"), (88, 16, "#083B3B")):
        way = [on(math.radians(start + swing * math.sin(5 * u) * (1 - u)), 1 - 0.94 * u) for u in s]
        c.path(way, color="white", width=3.6)
        c.path(way, color=colour, width=1.8, arrow="->")
    way = [on(PIT[0] + math.radians(22) * (1 - u) ** 1.5, 1 - (1 - PIT[1]) * u) for u in s] + [(px, py - 0.45)]
    c.path(way, color="white", width=3.6)
    c.path(way, color=HOT, width=1.8, arrow="->")
    c.arrow((1.75, 6.4), (1.75, 1.2), color="ink", width=1.2)
    c.text((1.65, 4.05), STRUT + "energy", pos="left", gap=0)
    c.text((1.65, 3.6), STRUT + "falls", pos="left", gap=0)
    c.arrow((X - A, 7.55), (X + A, 7.55), both=True, color="ink", width=1.0)
    c.text((X, 7.6), STRUT + "how many shapes are left", pos="above", gap=2)
    beads(c, opened(12.0, 6.35, 0.3), r=0.11, width=1.2)
    c.text((12.0, 5.55), STRUT + "many shapes")
    beads(c, opened(11.9, 3.55, 0.21, tails=((140, 100, 60, 90, 120), (140, 100, 60, 90, 120))), SMALL, r=0.1, width=1.2)
    c.text((11.9, 2.75), STRUT + "stuck in a pit", color=HOT)
    ball(c, 8.9, 1.15, 0.27, r=0.1)
    c.text((9.6, 1.15), STRUT + "native state", pos="right", gap=2)
