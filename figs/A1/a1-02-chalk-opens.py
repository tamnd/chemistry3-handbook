"""A1, Chapter 2, fig:sep-chalk. Acid takes chalk apart: the calcium ions go into the water, the carbon leaves as carbon dioxide."""

import math

from _a1_02 import ANALYTE, STRUT, TITRANT, WATER, box, go, lines, page, tint

from chb.figlib import FULL, figure

H = 2.7


def calcium(c, x, y):
    c.circle((x, y), 0.2, n=28, fill=tint(ANALYTE, 0.25), color=ANALYTE, width=0.8)
    c.text((x, y), r"\footnotesize\sffamily 2+", color="white")


def group(c, x, y, r=0.105, turn=90):
    """A carbonate ion: one carbon with three oxygens."""
    for k in range(3):
        a = math.radians(turn + 120 * k)
        c.circle((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a)), r, n=20, fill="#E57373", color="#7F1D1D", width=0.6)
    c.circle((x, y), 0.09, n=20, fill="#374151", color=None)


def gas(c, x, y):
    """A molecule of carbon dioxide."""
    for s in (-0.2, 0.2):
        c.circle((x + s, y), 0.12, n=20, fill="#E57373", color="#7F1D1D", width=0.6)
    c.circle((x, y), 0.11, n=20, fill="#374151", color=None)


def proton(c, x, y):
    c.circle((x, y), 0.14, n=24, fill="white", color=TITRANT, width=1.2)
    c.segment((x - 0.07, y), (x + 0.07, y), color=TITRANT, width=1.0)
    c.segment((x, y - 0.07), (x, y + 0.07), color=TITRANT, width=1.0)


FREE = ((5.6, 1.3), (6.9, 0.9), (8.4, 1.5), (7.7, 2.1), (6.0, 2.5))
GAS = ((5.0, 5.9), (6.4, 6.35), (7.3, 5.7), (8.3, 6.2))
assert len(FREE) == len(GAS) + 1            # the fifth molecule is still on its way up


@figure("a1-02-chalk-opens", size=(FULL, H), aspect="auto", kind="particles",
        alt="A block of chalk, a regular pattern of calcium ions and carbonate ions, lies in water. Protons come to its corner. Five calcium ions swim in the water. Four "
            "molecules of carbon dioxide are in the air, and a fifth one rises to them.")
def chalk(c):
    page(c, FULL, H)
    box(c, 0.2, 0.3, 9.6, 4.6, fill=WATER, color=None)
    c.segment((0.2, 4.6), (9.6, 4.6), color="#5B86B8", width=1.0)
    c.path([(0.2, 5.1), (0.2, 0.3), (9.6, 0.3), (9.6, 5.1)], color="#4B5563", width=1.4)
    c.polygon([(0.45, 0.4), (3.55, 0.4), (3.55, 2.48), (3.02, 2.48), (3.02, 2.98), (2.52, 2.98), (2.52, 3.5), (0.45, 3.5)], fill="#F8FAFC", color="#94A3B8", width=1.0)
    for i in range(6):
        for j in range(6):
            if i + j < 9:
                x, y = 0.72 + 0.51 * i, 0.68 + 0.51 * j
                (calcium if (i + j) % 2 == 0 else group)(c, x, y)
    for x, y, dx, dy in ((4.5, 3.9, -0.5, -0.35), (4.9, 3.1, -0.7, -0.05), (3.5, 4.2, -0.2, -0.45), (4.6, 2.3, -0.6, 0.1)):
        proton(c, x, y)
        go(c, (x + 0.3 * dx, y + 0.3 * dy), (x + dx * 1.2, y + dy * 1.2), color=TITRANT, width=0.9)
    for x, y in FREE:
        calcium(c, x, y)
    for x, y in GAS:
        gas(c, x, y)
    gas(c, 6.1, 3.7)
    go(c, (6.1, 4.0), (6.1, 5.3), color="#7F1D1D", width=1.1)
    go(c, (4.0, 1.7), (5.1, 1.5), color=ANALYTE, width=1.1)
    lines(c, 9.9, 1.6, ("\\textbf{into the water}", "calcium ions:", "all of the calcium"), pos="right", color=ANALYTE)
    lines(c, 9.9, 5.75, ("\\textbf{into the air}", "carbon dioxide:", "all of the carbon"), pos="right", color="#7F1D1D")
    lines(c, 10.2, 3.65, ("a proton",), pos="right", color=TITRANT)
    proton(c, 10.0, 3.67)
    assert STRUT
