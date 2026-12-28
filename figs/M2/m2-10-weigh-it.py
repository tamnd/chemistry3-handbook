"""M2 Chapter 10, Section 10.2: one formula built in two ways, the charges about an empty place, the two densities, the edge, and the sheet of the data lab."""

from _m2_10 import *
from chb.figlib import WIDE


@figure("m2-10-two-ways-to-the-same-formula", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two layers with the same 29 ions, 14 of iron and 15 of oxygen. Left, one of the 15 places for iron is empty and the layer has 30 places. Right, all 28 places are full, and one more oxide ion is squeezed in between them.")
def two_ways(c):
    page(c, FULL, 2.45)
    s = 0.86
    iron_layer(c, 0.95, 1.65, 6, 5, s, ((2, 2),), ((4, 2), (1, 3)))
    iron_layer(c, 7.35, 2.08, 7, 4, s, (), ((2, 2), (5, 1)), ((3.5, 1.5),), push={(3, 1): (-0.2, -0.2), (4, 2): (0.2, 0.2), (3, 2): (-0.15, 0.15), (4, 1): (0.16, -0.16)})
    for x, a, b in ((0.95 + 2.5 * s, "an empty place for iron", "30 places for 29 ions"), (7.35 + 3 * s, "oxygen between the places", "28 places for 29 ions")):
        words(c, x, 0.85, a)
        words(c, x, 0.38, b, colour="mutedtext")


@figure("m2-10-iron-with-three-charges", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A layer of iron and oxide ions with one empty place for iron and two iron ions with three charges near it. At the right the sum: the empty place counts as minus two, each of the two ions counts as plus one, together zero.")
def three_charges(c):
    page(c, FULL, 2.2)
    s = 0.86
    iron_layer(c, 0.95, 1.05, 8, 5, s, ((3, 1),), ((5, 3), (2, 2)))
    for k, (sign, text, v, ink) in enumerate(((r"$\mathrm{V_{Fe}^{\prime\prime}}$", "an empty place", "$-2$", POS), (r"$\mathrm{Fe_{Fe}^{\bullet}}$", "iron with 3+", "$+1$", OTHER), (r"$\mathrm{Fe_{Fe}^{\bullet}}$", "iron with 3+", "$+1$", OTHER))):
        y = 4.35 - 0.8 * k
        words(c, 8.35, y, sign, "right", ink)
        words(c, 9.5, y, text, "right")
        words(c, 13.1, y, v, "left")
    c.segment((8.35, 2.3), (13.1, 2.3), color="ink", width=0.9)
    words(c, 9.5, 1.85, "sum", "right")
    words(c, 13.1, 1.85, "0", "left")


XS = (0, 0.02, 0.04, 0.06, 0.08, 0.1)


@figure("m2-10-two-densities", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Density against x from 0 to 0.1. Both lines start at 5.87 grams per cubic centimetre. The line for added oxygen rises to 6.24. The line for empty places falls to 5.64. Six measured points lie just below the falling line, between 5.61 and 5.73.")
def two_densities(c):
    page(c, FULL, 2.9)
    at = plot(c, 1.55, 1.25, 7.9, 5.35, (0, 0.105), (5.5, 6.3), XS, (5.6, 5.8, 6.0, 6.2), "x in Fe$_{1-x}$O", "density in g/cm³")
    curve(c, at, lambda x: added(x, edge(x)), 0, 0.1, AMBER, 2.2)
    curve(c, at, lambda x: gaps(x, edge(x)), 0, 0.1, TEAL, 2.2)
    for x, _, d in WUESTITE:
        dot(c, at(x, d), "ink")
    words(c, 9.75, at(0, added(0.1, edge(0.1)))[1], "oxygen is added", "right", AMBER)
    words(c, 9.75, at(0, gaps(0.1, edge(0.1)))[1] + 0.22, "places for iron", "right", TEAL)
    words(c, 9.75, at(0, gaps(0.1, edge(0.1)))[1] - 0.22, "are empty", "right", TEAL)
    dot(c, (2.1, 2.15), "ink")
    words(c, 2.35, 2.15, "measured", "right")


@figure("m2-10-edge-against-x", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Edge of the cell against x. Six filled points of 1933 lie near a straight line that falls from 433.2 picometres at x equal to 0 to 427.5 at x equal to 0.1. A square of 1996 at x equal to 0.075 lies 1.8 picometres above the line.")
def edges(c):
    page(c, FULL, 2.75)
    at = plot(c, 1.55, 1.25, 7.9, 4.95, (0, 0.105), (427, 434), XS, (428, 430, 432, 434), "x in Fe$_{1-x}$O", "edge in pm")
    curve(c, at, edge, 0, 0.05, TEAL, 1.6, dash="dashed")
    curve(c, at, edge, 0.05, 0.1, TEAL, 2.0)
    for x, a, _ in WUESTITE:
        dot(c, at(x, a), "ink")
    p = at(0.075, 430.64)
    c.polygon([(p[0] - 0.12, p[1] - 0.12), (p[0] + 0.12, p[1] - 0.12), (p[0] + 0.12, p[1] + 0.12), (p[0] - 0.12, p[1] + 0.12)], fill=OTHER, color=OTHER)
    words(c, p[0] + 0.25, p[1] + 0.1, "1996", "right", OTHER)
    words(c, 9.75, at(0, 428.4)[1], "six crystals", "right")
    words(c, 9.75, at(0, 428.4)[1] - 0.45, "of 1933", "right")
    words(c, *at(0.024, 432.75), "nobody had these", "right", "mutedtext")


def short(x, model):
    """Density of an invented oxide MO(2-x) with M = 100 and an edge of 540 pm."""
    m = 100 + O * (2 - x) if model == "empty" else 100 * 2 / (2 - x) + 2 * O
    return 4 * m / AV / 5.4**3


@figure("m2-10-check-which-model", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Density of an oxide that is short of oxygen, against x from 0 to 0.2. Line A rises from 5.57 to 6.04, line B falls slowly from 5.57 to 5.43. A ring at x equal to 0.12 lies on line B.")
def which(c):
    page(c, WIDE, 2.4)
    at = plot(c, 1.55, 1.25, 7.4, 4.05, (0, 0.21), (5.2, 6.2), (0, 0.05, 0.1, 0.15, 0.2), (5.2, 5.4, 5.6, 5.8, 6.0, 6.2), "x in MO$_{2-x}$", "density in g/cm³")
    curve(c, at, lambda x: short(x, "added"), 0, 0.2, AMBER, 2.2)
    curve(c, at, lambda x: short(x, "empty"), 0, 0.2, TEAL, 2.2)
    dot(c, at(0.12, short(0.12, "empty") - 0.01), "ink", 0.13, True)
    words(c, 9.1, at(0, short(0.2, "added"))[1], "A", "right", AMBER)
    words(c, 9.1, at(0, short(0.2, "empty"))[1], "B", "right", TEAL)


@figure("m2-10-lab-weigh-the-model", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A sheet with six lines for six crystals of wüstite. Three columns are filled: iron for one oxygen, the edge in picometres and the measured density. Three columns are empty: x, the density with empty places and the density with added oxygen. A seventh line stands for the mean of the differences.")
def sheet(c):
    page(c, FULL, 2.9)
    xs, w = [0.35], (2.0, 1.9, 2.1, 1.6, 2.55, 2.55)
    for v in w:
        xs.append(xs[-1] + v)
    top, h = 7.1, 0.72
    for k, (a, b) in enumerate((("iron for one", "oxygen"), ("edge", "in pm"), ("measured", "density"), ("$x$", ""), ("density, places", "for iron empty"), ("density, oxygen", "added"))):
        m = (xs[k] + xs[k + 1]) / 2
        words(c, m, top - 0.32, a, colour="mutedtext")
        if b:
            words(c, m, top - 0.76, b, colour="mutedtext")
    y = top - 1.1
    c.segment((xs[0], y), (xs[-1], y), color="ink", width=1.0)
    for x, a, d in sorted(WUESTITE):
        for k, t in enumerate((f"{1 - x:.3f}", f"{a:.2f}", f"{d:.2f}")):
            words(c, (xs[k] + xs[k + 1]) / 2, y - h / 2, t)
        y -= h
        c.segment((xs[0], y), (xs[-1], y), color="#9CA3AF", width=0.7)
    words(c, xs[0] + 0.1, y - h / 2, "measured minus computed, mean of the six:", "right")
    y -= h
    c.segment((xs[4], y), (xs[-1], y), color="#9CA3AF", width=0.7)
    for k, v in enumerate(xs):
        c.segment((v, top - 0.05), (v, y if k > 3 else y + h), color="#9CA3AF" if k > 2 else PALE, width=0.7)


@figure("m2-10-problem-drawn-layer", size=(WIDE, 2.4), aspect="auto", kind="drawing",
        alt="A layer with 8 columns and 5 rows of places. Of the 20 places for positive ions three are empty. All 20 places for oxide ions are full. The charges of the positive ions are not written.")
def drawn(c):
    page(c, WIDE, 2.4)
    s = 0.98
    at = layer(c, 1.95, 0.95, 8, 5, s, "Fe2+", "O2-", faults={(1, 1): None, (4, 2): None, (6, 4): None}, sign=False)
    for i in range(8):
        for j in range(5):
            if (i + j) % 2 == 0 and (i, j) not in ((1, 1), (4, 2), (6, 4)):
                words(c, *at(i, j), "Fe", size="footnotesize")
            elif (i + j) % 2:
                words(c, *at(i, j), r"2$-$")


@figure("m2-10-error-extra-oxygen", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Left, a layer in which an additional oxide ion pushes its neighbours apart, with a cross and the density 6.04. Right, a layer with an empty place for iron and two iron ions with three charges, with a hook and the density 5.74. Below: six measured crystals lie 6 to 10 percent under the first number and about 1 percent under the second.")
def error(c):
    page(c, FULL, 2.55)
    s = 0.8
    iron_layer(c, 1.3, 2.35, 6, 5, s, (), ((1, 3), (4, 2)), ((2.5, 2.5),), push={(2, 3): (-0.16, 0.16), (3, 2): (0.16, -0.16), (2, 2): (-0.2, -0.2), (3, 3): (0.2, 0.2)})
    iron_layer(c, 8.0, 2.35, 6, 5, s, ((2, 2),), ((4, 2), (1, 3)))
    cross(c, 6.05, 4.0, 0.22)
    hook(c, 12.75, 4.0, 0.24)
    for x, a, b in ((1.3 + 2.5 * s, "oxygen between the places", "6 to 10\\% too heavy"), (8.0 + 2.5 * s, "places for iron are empty", "about 1\\% too heavy")):
        words(c, x, 1.25, a)
        words(c, x, 0.75, b, colour="mutedtext")
