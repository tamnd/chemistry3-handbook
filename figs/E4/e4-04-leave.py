"""E4, Chapter 4: the figures of the section on crystals that leave a melt."""

import math
import random

from _e4_01 import (
    BACK,
    CRUST,
    FILL,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    arrow,
    curve,
    lead,
    left,
    mark,
    page,
    plot,
    rect,
    says,
    tint,
    words,
)
from _e4_04 import (
    GARNET,
    OLIVINE,
    PLAGIOCLASE,
    PYROXENE,
    table,
)
from chb.figlib import FULL, figure

AMPHIBOLE, MICA = "#3F5D4E", "#4A3B32"

# molar masses in g/mol, as in the sums of the chapter
MASS = {"SiO2": 60.084, "MgO": 40.304, "FeO": 71.844, "Al2O3": 101.961, "CaO": 56.077, "Na2O": 61.979}
START = {"SiO2": 49.0, "Al2O3": 16.0, "MgO": 11.0, "FeO": 8.0, "CaO": 12.0}


def recipe(moles):
    """Percent by mass of the oxides, from their moles."""
    whole = sum(n * MASS[k] for k, n in moles.items())
    return {k: 100 * n * MASS[k] / whole for k, n in moles.items()}


OLIVINE_90 = recipe({"MgO": 1.8, "FeO": 0.2, "SiO2": 1.0})


def rest(oxide, percent):
    """Percent of an oxide in the rest of the melt, when so many percent have left as olivine (eq:fdr-what-is-left)."""
    x = percent / 100
    return (START[oxide] - x * OLIVINE_90.get(oxide, 0.0)) / (1 - x)


for name, at_ten in (("SiO2", 49.9), ("Al2O3", 17.8), ("MgO", 6.7)):
    if abs(rest(name, 10) - at_ten) > 0.05:
        raise ValueError((name, rest(name, 10)))


def crystal(x, y, r, turn):
    """A six-sided crystal, longer than wide."""
    pts = [(1.25, 0), (0.62, 0.72), (-0.62, 0.72), (-1.25, 0), (-0.62, -0.72), (0.62, -0.72)]
    return [(x + r * (a * math.cos(turn) - b * math.sin(turn)), y + r * (a * math.sin(turn) + b * math.cos(turn))) for a, b in pts]


@figure("e4-04-crystals-sink", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A chamber in the crust with orange melt. Green crystals of olivine fall through it and lie in a layer on the floor. An arrow down says that magnesium goes with them. An arrow that turns in the melt says that aluminium stays.")
def sink(c):
    """E4, Chapter 4, fig:fdr-sink."""
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 0.1, 13.35, 0.85, 7.2
    rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(CRUST, 0.72), layer=BACK)
    mid, base, w, h = 5.3, 1.45, 4.2, 5.0

    def wall(n=80):
        out = []
        for i in range(n):
            t = 2 * math.pi * i / n
            a, b = math.cos(t), math.sin(t)
            p = 0.42
            out.append((mid + w * math.copysign(abs(a) ** p, a), base + h / 2 + h / 2 * math.copysign(abs(b) ** p, b)))
        return out

    c.path(wall(), closed=True, color=CRUST, width=1.4, fill=tint(MELT, 0.62), layer=FILL)
    rng, spots = random.Random(21), []
    # the layer on the floor: crystals close together
    for row in range(3):
        for k in range(20):
            x = mid - w + 0.42 + 0.4 * k + (0.2 if row % 2 else 0) + rng.uniform(-0.04, 0.04)
            if abs(x - mid) < w - (0.95, 0.6, 0.35)[row]:
                c.path(crystal(x, base + 0.24 + 0.31 * row, 0.19, rng.uniform(-0.3, 0.3)), closed=True, color=OLIVINE, width=0.7, fill=tint(OLIVINE, 0.35), layer=MAIN)
    while len(spots) < 17:
        p = rng.uniform(mid - w + 0.5, mid + w - 0.5), rng.uniform(base + 1.45, base + h - 0.4)
        if any(math.hypot(p[0] - a, p[1] - b) < 0.75 for a, b in spots) or (p[1] > 5.3 and abs(p[0] - mid) > w - 1.0) or (abs(p[0] - 3.1) < 1.55 and 3.2 < p[1] < 6.0) or (abs(p[0] - 7.1) < 1.6 and 3.6 < p[1] < 6.3):
            continue
        spots.append(p)
        c.path(crystal(*p, 0.17, rng.uniform(0, 3.1)), closed=True, color=OLIVINE, width=0.7, fill=tint(OLIVINE, 0.35), layer=MAIN)
    arrow(c, (3.1, 4.75), (3.1, 3.35), colour=OLIVINE, width=2.4, layer=MARK)
    words(c, 3.1, 5.35, ["magnesium", "goes"])
    r = 0.42
    c.path([(7.1 + 1.5 * r * math.cos(t), 4.4 + r * math.sin(t)) for t in [2.6 - 5.1 * i / 50 for i in range(51)]], arrow="->", color=LINE, width=2.0, layer=MARK)
    words(c, 7.1, 5.5, ["aluminium", "stays"])
    left(c, 10.1, 5.6, ["melt, cooling"], colour=MELT)
    lead(c, (10.0, 5.6), (9.1, 5.3))
    left(c, 10.1, 3.7, ["crystals", "of olivine sink"], colour=OLIVINE)
    q = max((p for p in spots if p[1] < 4.6), key=lambda p: p[0])
    lead(c, (10.0, 3.85), (q[0] + 0.2, q[1]))
    left(c, 10.1, 1.8, ["layer of olivine"], colour=OLIVINE)
    lead(c, (10.0, 1.8), (mid + w - 1.0, base + 0.55))
    says(c, 13.35, 0.35, "drawn, not to scale")


@figure("e4-04-a-melt-loses-olivine", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="What the rest of the melt holds, in percent, against the olivine that has left, from 0 to 20 percent. The scale has two parts. Above, SiO2 rises slowly from 49 to 51. Below, Al2O3 rises from 16 to 20, and MgO falls steeply from 11 to 1.4.")
def loses(c):
    """E4, Chapter 4, fig:fdr-loses-olivine."""
    page(c, FULL, 3.3)
    x0, x1 = 1.5, 10.6
    at = plot(c, (x0, 1.55, x1, 5.55), (0, 20), (0, 22), (0, 5, 10, 15, 20), (0, 5, 10, 15, 20), "olivine that has left, in percent", "", grid=True)

    def top(u, v):
        return at(u, 0)[0], 6.2 + 0.25 * (v - 48)

    # the scale is broken: the upper part begins at 48
    for y in (5.98, 6.08):
        c.segment((x0 - 0.16, y - 0.07), (x0 + 0.16, y + 0.07), width=1.0, layer=MARK)
    c.path([(x0, 6.08), (x0, 7.5)], arrow="->", width=1.0)
    for v in (48, 50, 52):
        y = top(0, v)[1]
        c.segment((x0, y), (x1, y), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, y), (x0, y), width=0.8)
        words(c, x0 - 0.1, y, str(v), pos="left", gap=1.5)
    for u in (0, 5, 10, 15, 20):
        c.segment(top(u, 48), top(u, 52), color="light", width=0.6, layer=BACK)
    words(c, 1.25, 7.95, "percent of the rest of the melt", pos="right", colour="mutedtext")
    for oxide, f, colour in (("SiO2", top, "#6C7480"), ("Al2O3", at, PLAGIOCLASE), ("MgO", at, OLIVINE)):
        curve(c, f, lambda v, k=oxide: rest(k, v), 0, 20, colour=colour, width=2.4)
        for v in (0, 5, 10, 15, 20):
            mark(c, *f(v, rest(oxide, v)), colour=colour, r=0.07)
        y = f(20, rest(oxide, 20))[1]
        c.text((x1 + 0.35, y + (0.18 if oxide != "MgO" else 0.35)), r"\strut " + {"SiO2": r"SiO$_2$", "Al2O3": r"Al$_2$O$_3$", "MgO": "MgO"}[oxide], pos="right", color=colour, gap=0)
        left(c, x1 + 0.35, y - (0.24 if oxide != "MgO" else 0.07), f"{START[oxide]:.0f} to " + (f"{rest(oxide, 20):.0f}" if oxide != "MgO" else f"{rest(oxide, 20):.1f}"))
    says(c, 13.35, 0.3, "computed, olivine with 9 Mg for 1 Fe")


@figure("e4-04-order-of-crystals", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="Bowen's row, from hot at the top to cooler at the bottom. On the left four boxes, one below the other: olivine, pyroxene, amphibole, dark mica. On the right one long bar that changes its shade: plagioclase, at first with much calcium, at the end with much sodium. Both lead to three boxes in one line: potassium feldspar, pale mica, quartz.")
def order(c):
    """E4, Chapter 4, fig:fdr-order."""
    page(c, FULL, 3.35)
    hot, low = 7.75, 3.0
    arrow(c, (0.75, hot), (0.75, 1.45), width=2.0)
    left(c, 0.1, 8.1, "about 1200 °C")
    left(c, 0.95, 3.3, "cooler")
    left_x, right_x = 4.0, 9.6
    names = (("olivine", OLIVINE), ("pyroxene", PYROXENE), ("amphibole", AMPHIBOLE), ("dark mica", MICA))
    step = (hot - low) / 4
    for i, (t, colour) in enumerate(names):
        y = hot - step * (i + 0.5)
        rect(c, left_x - 1.35, y - 0.36, left_x + 1.35, y + 0.36, colour=colour, width=1.0, fill=tint(colour, 0.7))
        words(c, left_x, y, t)
        if i < 3:
            arrow(c, (left_x, y - 0.38), (left_x, y - step + 0.4), width=1.4)
    n = 40
    for i in range(n):
        a = hot - 0.2 - (hot - low - 0.4) * i / n
        b = max(low + 0.2, hot - 0.2 - (hot - low - 0.4) * (i + 1.5) / n)
        rect(c, right_x - 1.9, b, right_x + 1.9, a, colour=None, width=0, fill=tint(PLAGIOCLASE, 0.45 + 0.45 * i / (n - 1)), layer=FILL)
    rect(c, right_x - 1.9, low + 0.2, right_x + 1.9, hot - 0.2, colour=PLAGIOCLASE, width=1.0)
    words(c, right_x, hot - 0.85, ["plagioclase", "with much calcium"])
    arrow(c, (right_x, hot - 1.55), (right_x, low + 1.55), width=1.4)
    words(c, right_x, low + 0.85, ["plagioclase", "with much sodium"])
    y = 1.75
    for x, t, w, colour in ((3.75, "potassium feldspar", 1.75, GARNET), (7.35, "pale mica", 1.2, "#B9A98C"), (10.2, "quartz", 1.0, GREY)):
        rect(c, x - w, y - 0.36, x + w, y + 0.36, colour=colour, width=1.0, fill=tint(colour, 0.8))
        words(c, x, y, t)
    c.segment((5.5, y), (6.15, y), width=1.2)
    c.segment((8.55, y), (9.2, y), width=1.2)
    arrow(c, (left_x, hot - step * 3.5 - 0.38), (left_x, y + 0.4), width=1.4)
    arrow(c, (right_x, low + 0.18), (right_x, y + 0.4), width=1.4)
    words(c, 6.55, 5.35, ["an order,", "no law"], colour="mutedtext")
    says(c, 13.35, 0.45, "drawn after an encyclopedia")


@figure("e4-04-check-what-is-left", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="A table with five oxides in percent, first in the melt, then in the plagioclase: SiO2 49.9 and 49.6, Al2O3 17.8 and 32.3, CaO 13.3 and 15.1, MgO 6.7 and 0, FeO 7.8 and 0.")
def check(c):
    """E4, Chapter 4, fig:fdr-check-left."""
    page(c, FULL, 2.05)
    # plagioclase with 75 percent of anorthite by mass and 25 percent of albite
    anorthite = recipe({"CaO": 1, "Al2O3": 1, "SiO2": 2})
    albite = recipe({"Na2O": 1, "Al2O3": 1, "SiO2": 6})
    solid = {k: 0.75 * anorthite.get(k, 0.0) + 0.25 * albite.get(k, 0.0) for k in START}
    writes = {"SiO2": r"SiO$_2$", "Al2O3": r"Al$_2$O$_3$", "CaO": "CaO", "MgO": "MgO", "FeO": "FeO"}
    rows = [(writes[k], f"{rest(k, 10):.1f}", f"{solid[k]:.1f}" if solid[k] else "0") for k in ("SiO2", "Al2O3", "CaO", "MgO", "FeO")]
    if [r[1:] for r in rows] != [("49.9", "49.6"), ("17.8", "32.3"), ("13.3", "15.1"), ("6.7", "0"), ("7.8", "0")]:
        raise ValueError(rows)
    table(c, 1.2, 5.05, (2.6, 4.2, 4.2), 0.66, ("percent", "in the melt", "in the plagioclase"), rows, [GREY] * 5)
    says(c, 13.35, 0.4, "computed")
