"""I1, Chapter 1, Section 2: group 13 in photographs, the resistivity of group 14, the stair, and the oxides."""

import math

from chb.figlib import FULL, figure, photo

from _i1_01 import ACID, BASE, BOTH, HALF, HALVES, MARK, METAL, METALS, OTHER, SPOT, Map, page, rect, words

COLOURS = "real"   # the photographs keep their colours in the dark mode of the site

OXIDES = {"base": "Li Na K Rb Cs Mg Ca Sr Ba In", "both": "Be Al Ga Tl Ge Sn Pb Sb Bi Te", "acid": "B C N Si P S Cl As Se"}
KIND = {s: k for k, line in OXIDES.items() for s in line.split()}


@figure("i1-01-boron-to-thallium", size=(FULL, 0.98), kind="photograph",
        alt="Five photographs in a row: black, glittering pieces of boron, a silvery piece of aluminium, bright crystals of gallium, bars of indium, and grey "
            "thallium in a sealed glass tube.")
def column(c):
    page(c, FULL, 0.98)
    shots = (("boron", photo.read("photos/boron-pieces")), ("aluminium", photo.read("photos/aluminium-piece")),
             ("gallium", photo.read("photos/gallium-crystals")), ("indium", photo.read("photos/indium-bars")),
             ("thallium", photo.read("photos/thallium-ampoule")))
    for i, (name, shot) in enumerate(shots):
        x = 0.05 + 2.7 * i
        photo.show(c, shot, 2.55, at=(x, 2.42), bar=False, credit=False)
        words(c, x + 1.27, 0.32, name)


@figure("i1-01-electrons-shared-or-not", size=(0.95 * FULL, 2.3), kind="graph",
        alt="Bars on an axis from ten to the minus eight to ten to the twelve ohm metres. Diamond reaches ten to the twelve, silicon 2300, germanium 0.46, "
            "tin and lead about ten to the minus seven, and graphite along its sheets about three times ten to the minus six.")
def resist(c):
    page(c, 0.95 * FULL, 2.3)
    x0, k, low = 3.2, 0.455, 0.95
    for e in range(-8, 13, 2):
        x = x0 + k * (e + 8)
        c.segment((x, low), (x, 5.35), color="light", width=0.5)
        c.segment((x, low), (x, low - 0.1), width=0.7)
        c.label((x, low - 0.1), f"10^{{{e}}}", pos="below", size="footnotesize", gap=2, tick=True)
    c.segment((x0, low), (x0 + 20 * k, low), width=0.7)
    words(c, x0 - 0.35, low - 0.32, "\u03a9 m", pos="left")
    for i, (name, value, fill) in enumerate((("C, diamond", 1e12, OTHER), ("C, graphite", 3e-6, METAL), ("Si, silicon", 2300, HALF),
                                             ("Ge, germanium", 0.46, HALF), ("Sn, tin", 1.15e-7, METAL), ("Pb, lead", 2.1e-7, METAL))):
        y = 5.0 - 0.73 * i
        rect(c, x0, y - 0.24, x0 + k * (math.log10(value) + 8), y + 0.24, fill=fill, width=0.8)
        words(c, x0 - 0.15, y, name, pos="left")


@figure("i1-01-stairs-of-metals", size=(FULL, 2.75), kind="periodic-table",
        alt="The main groups in three colours. Blue metals at the left and below, pale non-metals at the upper right, and between them six yellow squares, "
            "B, Si, Ge, As, Sb and Te. A thick line goes down in steps from the left of boron to the right of polonium.")
def stairs(c):
    page(c, FULL, 2.75)
    m = Map(c, 0.7, 6.4, 1.15, 0.98)
    fills = {s: METAL if s in METALS else HALF if s in HALVES else OTHER for s in SPOT}
    fills["At"] = "white"
    m.all(fills)
    m.heads()
    m.stair()
    for y, fill, name in ((4.9, METAL, "metal"), (4.1, HALF, "half-metal"), (3.3, OTHER, "non-metal"), (2.5, "white", "not known")):
        rect(c, 10.75, y - 0.22, 11.3, y + 0.22, fill=fill, color="muted", width=0.6)
        words(c, 11.4, y, name, pos="right")


@figure("i1-01-oxide-colours", size=(FULL, 3.0), kind="periodic-table",
        alt="The map of the main groups coloured by the highest usual oxide. Base: groups 1 and 2 without beryllium, and indium. Both: Be, Al, Ga, Ge, Sn, Sb, Te, Tl, "
            "Pb and Bi, a band that goes down to the right. Acid: B, C, N, Si, P, S, Cl, As and Se. The other squares are white.")
def oxides(c):
    page(c, FULL, 3.0)
    m = Map(c, 0.75, 7.05, 1.5, 1.1)
    m.all({}, words=False)
    m.heads()
    for s, kind in KIND.items():
        m.square(s, {"base": BASE, "both": BOTH, "acid": ACID}[kind], word="")
        x, y = m.at(s)
        c.label((x, y + 0.2), rf"\mathrm{{{s}}}", pos="center", gap=0)
        words(c, x, y - 0.25, kind)
    for s in SPOT:
        if s not in KIND and SPOT[s][1] < 7:
            m.square(s, "white")


@figure("i1-01-check-place-the-line", size=(FULL, 1.75), kind="periodic-table",
        alt="Three small empty maps with a thick line. In A the line goes down to the right in steps from group 13. In B it goes up to the right in steps. In C it goes down to "
            "the right like A, one square farther to the left and below.")
def place_the_line(c):
    page(c, FULL, 1.75)
    ways = {"A": [(2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7)],
            "B": [(2, 7), (2, 6), (3, 6), (3, 5), (4, 5), (4, 4), (5, 4), (5, 3), (6, 3), (6, 2)],
            "C": [(2, 2), (2, 4), (3, 4), (3, 5), (4, 5), (4, 6), (5, 6), (5, 7)]}
    for n, (letter, way) in enumerate(ways.items()):
        m = Map(c, 0.1 + 4.58 * n, 3.75, 0.5, 0.62, gap=0.14, first=2)
        for row in range(2, 7):
            for i in range(8):
                border = [r for a, r in way if a == i] or [r for a, r in way if a == i + 1]
                left = i < 2 or (i < max(a for a, _ in way) and row >= max(r for a, r in way if a == i)) if letter != "B" else \
                    i < 2 or (i < 6 and row < min(r for a, r in way if a == i))
                m.square((i, row), METAL if left else "white", width=0.4)
        pts = []
        for a, r in way:
            x = m.x + a * m.w + m.gap
            pts.append((x, m.y - (r - 2) * m.h))
        c.path(pts, color=MARK, width=3)
        words(c, 2.15 + 4.58 * n, 0.25, letter)
