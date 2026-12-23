"""I1, Chapter 7, the problems and the summary: three drawings of the borohydride ion, a foil over a tray, the molecule Al2Cl6 from
two sides, and the group from boron to thallium."""

import math

import numpy as np
from _i1_07 import (
    LINKS,
    MARK,
    SMALL,
    STICK,
    ce,
    dimer,
    letters,
    lone,
    model,
    page,
    rect,
)
from chb.figlib import FULL, figure, tint
from chb.figlib import elements as el

COLOURS = "real"


@figure("i1-07-problem-borohydride", size=(0.95 * FULL, 2.0), kind="structure",
        alt="Three drawings of a boron atom with four hydrogen atoms and a minus sign. A: four plain lines in a cross. B: the same cross with a pair of dots at boron. "
            "C: two plain lines, one wedge and one broken line.")
def three(c):
    w = 0.95 * FULL
    page(c, w, 2.0)
    for n, name in enumerate("ABC"):
        m = np.array((2.54 * w * (n + 0.5) / 3, 2.5))
        c.text((m[0] - 1.75, 4.6), name, pos="right", gap=0, size="large")
        arms = (0, 90, 180, 270) if n < 2 else (90, 200, 250, 335)
        for a in arms:
            u = np.array((math.cos(math.radians(a)), math.sin(math.radians(a))))
            v = np.array((-u[1], u[0]))
            e = m + 1.25 * u
            if n == 2 and a == 250:
                p, q = m + 0.3 * u, e - 0.24 * u
                c.polygon([p, q + 0.14 * v, q - 0.14 * v], fill="ink", color=None)
            elif n == 2 and a == 200:
                for t in np.linspace(0.32, 0.98, 7):
                    p = m + t * u
                    c.segment(p + 0.14 * t * v, p - 0.14 * t * v, width=1.2)
            else:
                c.segment(m, e, width=1.4)
            letters(c, e, "H", 0.24)
        letters(c, m, "B", 0.26)
        if n == 1:
            lone(c, m, 45, 0.42)
        c.label(m + (1.45, 1.35), r"{-}", pos="center", gap=0, size="large")


@figure("i1-07-problem-foil-and-tomato", size=(0.9 * FULL, 2.2), kind="drawing",
        alt="A cut through a tray of steel filled with red sauce. A thin foil lies on both rims of the tray and hangs down in the middle until it touches the sauce. "
            "At the touching place are two small holes.")
def tray(c):
    w = 0.9 * FULL
    page(c, w, 2.2)
    x0, x1, low, top = 1.6, 8.4, 1.1, 3.5
    c.polygon([(x0 + 0.36, 2.55), (x0 + 0.62, low + 0.1), (x1 - 0.62, low + 0.1), (x1 - 0.36, 2.55)], fill="#C8442B", color=None)
    c.path([(x0 - 0.35, top), (x0 + 0.1, top), (x0 + 0.55, low), (x1 - 0.55, low), (x1 - 0.1, top), (x1 + 0.35, top)], color="#5B6470", width=4.5)
    sag = lambda x: top + 0.09 - 1.06 * math.sin(math.pi * (x - x0) / (x1 - x0)) ** 2
    assert sag(5) < 2.57 < sag(4)
    line = lambda a, b: [(x, sag(x)) for x in np.linspace(a, b, 40)]
    for a, b in ((x0, 4.72), (4.88, 5.12), (5.28, x1)):
        pts = line(a, b)
        if a == x0:
            pts = [(x0 - 0.45, top + 0.09), *pts]
        if b == x1:
            pts = [*pts, (x1 + 0.45, top + 0.09)]
        c.path(pts, color="#A4ACB8", width=2.6)
    c.segment((5.2, 2.8), (5.75, 4.55), color="muted", width=0.7)
    c.text((5.8, 4.7), "holes", pos="right", gap=0, size=SMALL)
    c.segment((2.9, 3.2), (3.0, 4.55), color="muted", width=0.7)
    c.text((3.0, 4.75), "foil of aluminium", pos="center", gap=0, size=SMALL)
    c.text((5.0, 1.75), "sour, salty sauce", pos="center", gap=0, size=SMALL, color="white")
    c.segment((8.35, 2.3), (9.1, 2.3), color="muted", width=0.7)
    c.text((9.15, 2.3), "tray of steel", pos="right", gap=0, size=SMALL)
    c.text((5.0, 0.45), "thickness of the foil: 0.015 mm", pos="center", gap=0, size=SMALL)


@figure("i1-07-problem-al2cl6", size=(0.9 * FULL, 2.4), kind="molecule-3d",
        alt="Two views of a molecule of two aluminium and six chlorine atoms. From the front: two aluminium atoms side by side, one chlorine atom over and one "
            "under the middle, each joined to both, and two chlorine atoms at each end. Along the line of the aluminium atoms: one aluminium atom, with "
            "chlorine above, below, left and right in a cross.")
def aluminium(c):
    w = 0.9 * FULL
    page(c, w, 2.4)
    places = dimer(206, 225, 320, 123)                      # the two links are measured; the distance and the angle are only for the drawing
    d = lambda i, j: float(np.linalg.norm(places[i] - places[j]))
    assert all(round(d(*b)) == (206 if n < 4 else 225) for n, b in enumerate(LINKS))
    size = {"Al": 0.36, "Cl": 0.33}
    atoms = [(p, "Al" if i < 2 else "Cl", size["Al" if i < 2 else "Cl"]) for i, p in enumerate(places)]
    k = 0.0108
    model(c, (3.35, 3.45), k, atoms, [(i, j, MARK if n > 3 else STICK, 3.0) for n, (i, j) in enumerate(LINKS)], turn=20, tilt=12, show="symbol")
    model(c, (9.9, 3.45), k, atoms, [(i, j, MARK if n > 3 else STICK, 3.0) for n, (i, j) in enumerate(LINKS)], turn=90, tilt=0, show="symbol")
    c.text((3.35, 0.45), "from the front", pos="center", gap=0, size=SMALL)
    c.text((9.9, 0.45), "along the two Al", pos="center", gap=0, size=SMALL)


ROWS = (("B", ("B2H6", "bridges"), "acid", "glass", (3,), "#F2C9BE"),
        ("Al", ("Al2Cl6", "pairs"), "two faces", "cans, window frames", (3,), "#BFE0DC"),
        ("Ga", ("Ga2Cl6", "pairs"), "two faces", "chips, bright small lamps", (3, 1), "#BFE0DC"),
        ("In", ("InCl3", "a solid"), "nearly two faces", "flat screens", (3, 1), "#D9EAF0"),
        ("Tl", ("TlCl", "a salt"), "base", "pictures of the heart", (1, 3), "#C9DDF2"))


@figure("i1-07-summary-group-13", size=(FULL, 3.0), kind="periodic-table",
        alt="A table with five rows. Boron: B2H6 with bridges, acid oxide, glass, plus 3. Aluminium: Al2Cl6 in pairs, oxide with two faces, cans and window frames, plus 3. Gallium: "
            "Ga2Cl6 in pairs, two faces, chips and lamps, plus 3 and smaller plus 1. Indium: InCl3, a solid, nearly two faces, flat screens, plus 3 and "
            "smaller plus 1. Thallium: TlCl, a salt, basic oxide, pictures of the heart, plus 1 and smaller plus 3.")
def group(c):
    page(c, FULL, 3.0)
    x = (0.75, 1.65, 4.9, 7.55, 12.0)
    for a, words in zip(x[1:4], ("hydride or chloride", "the oxide", "where you meet it"), strict=True):
        c.text((a, 7.2), words, pos="right", gap=0, size=SMALL, color="muted")
    c.text((x[4] + 0.1, 7.2), "number", pos="center", gap=0, size=SMALL, color="muted")
    for i, (s, (formula, words), oxide, where, numbers, colour) in enumerate(ROWS):
        y = 6.1 - 1.3 * i
        if i:
            c.segment((0.1, y + 0.65), (13.35, y + 0.65), color="light", width=0.7)
        el.atom(c, (x[0], y), s, r=0.42, show="symbol")
        c.label((x[1], y), ce(formula), pos="right", gap=0)
        c.text((x[1] + 1.35, y), words, pos="right", gap=0, size=SMALL)
        rect(c, x[2] - 0.12, y - 0.4, x[2] + 2.42, y + 0.4, fill=colour, color=None)
        c.text((x[2], y), oxide, pos="right", gap=0, size=SMALL)
        c.text((x[3], y), where, pos="right", gap=0, size=SMALL)
        for n, r in zip(numbers, (0.44, 0.3), strict=False):
            q = (x[4] + (0.95 if r < 0.4 else 0), y)
            c.circle(q, r, fill=tint(MARK, 0.55 if r > 0.4 else 0.85), width=0.7)
            c.label(q, f"+{n}", pos="center", gap=0, size=SMALL)
