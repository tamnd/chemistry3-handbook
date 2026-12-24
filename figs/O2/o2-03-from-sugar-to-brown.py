"""O2, Chapter 3, fig:imi-sugar-brown. Glucose with its ring open and an amino acid: the first step, and then many ways."""
# the record glucose-open, and the same drawing with N in the place of the oxygen atom of its aldehyde

import copy

from _o2_03 import FULL, IN, OUT, ce, figure, general, mark, math, mole, move, page, record, sign, words

H = 2.5
BROWN = "#7C4A1E"


def sugar(nitrogen):
    m = copy.deepcopy(record("glucose-open"))
    if nitrogen:
        m.atoms[0].symbol = "N"
        m.atoms.append(mole.Atom("C", h=3))
        m.bonds.append(mole.Bond(0, len(m.atoms) - 1))
        x, y = m.xy[0]
        m.xy.append((x + 0.866, y + 0.5))
    for i, a in enumerate(m.atoms):
        a.map = i + 1
    return m


@figure("o2-03-from-sugar-to-brown", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Glucose as an open chain with an aldehyde group, and an amine with R, give an imine, and water leaves: the letters A and L. From the imine "
            "many arrows go out in all directions. Three of them have words: the smell of bread, the smell of roast, large brown molecules. The "
            "others end at a question mark.")
def brown(c):
    page(c, FULL, H)
    y = 4.55
    d, at = general(c, sugar(False), 0.15, y, bond=0.55)
    mark(c, at(1), OUT, 0.2)
    words(c, 1.9, 3.15, "glucose, ring open")
    words(c, 4.4, y - 0.1, "$+$")
    d, at = general(c, "[NH2:1][CH3:2]", 4.95, y - 0.1, xy={1: (0, 0), 2: (0.866, 0.5)}, names={2: "R"}, bond=0.55, h={1: "left"})
    mark(c, at(1), IN, 0.2)
    words(c, 5.35, 3.15, "amino acid")
    sign(c, 7.1, y, "->", 1.1)
    move(c, "A", 6.8, y + 0.42)
    move(c, "L", 7.4, y + 0.42)
    words(c, 7.1, y - 0.35, "$-$ " + ce("H2O"), OUT)
    d, at = general(c, sugar(True), 8.4, y, names={13: "R"}, bond=0.55)
    mark(c, at(1), IN, 0.2)
    # the ways part
    x0, y0 = 10.4, 3.4
    for a, long in ((-172, 3.1), (-128, 1.9), (-84, 1.6), (-36, 2.3), (-10, 2.4)):
        dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((x0, y0), (x0 + long * dx, y0 + long * dy), color="muted", width=0.7, dash="dotted", arrow="->")
        words(c, x0 + (long + 0.2) * dx, y0 + (long + 0.2) * dy, "?", "muted")
    for p, t, pos in (((7.6, 1.6), "smell of bread", "left"), ((9.55, 1.0), "smell of roast", "center"), ((11.75, 1.15), "large and brown", "center")):
        c.arrow((x0, y0), p, color=BROWN, width=1.3)
        words(c, p[0] - (0.1 if pos == "left" else 0), p[1] - 0.28, t, BROWN, pos)
