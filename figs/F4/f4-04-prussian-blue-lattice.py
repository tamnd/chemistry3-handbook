"""F4, Chapter 4, fig:cpx-prussian-blue. A cube with the edge a/2 of Prussian blue, from entry 4343748 of the Crystallography
Open Database: a = 1016.6 pm, Fe to C 192 pm, C to N 112 pm, N to Fe 204 pm along each edge."""

import itertools
import math

from _f4_models import model, place
from _f4_tags import MARK, page

from chb.figlib import FULL, figure

EDGE = 10.166 / 2
FE_C, C_N, FE_O = 1.92, 1.12, 2.04
HOLE = (1, 1, 1)


def build():
    atoms, xyz, bonds, words = [], [], [], {}

    def add(symbol, p):
        atoms.append(symbol)
        xyz.append(tuple(EDGE * (v - 0.5) for v in p))
        return len(atoms) - 1

    iron = {}
    for p in itertools.product((0, 1), repeat=3):
        two = sum(p) % 2 == 1                      # carbon is next to iron(II), nitrogen next to iron(III)
        if p != HOLE:
            iron[p] = add("Fe", p)
            words[iron[p]] = r"\mathrm{II}" if two else r"\mathrm{III}"
    for p in iron:
        if sum(p) % 2 == 0:
            for k in range(3):
                q = tuple(1 - v if i == k else v for i, v in enumerate(p))
                to = lambda d, p=p, q=q: tuple(a + d / EDGE * (b - a) for a, b in zip(p, q, strict=True))
                if q == HOLE:
                    bonds.append((iron[p], add("O", to(FE_O))))
                else:
                    n, m = add("N", to(EDGE - FE_C - C_N)), add("C", to(EDGE - FE_C))
                    bonds += [(iron[p], n), (n, m), (m, iron[q])]
    return atoms, xyz, bonds, words


@figure("f4-04-prussian-blue-lattice", size=(FULL, 2.9), aspect="auto", kind="crystal",
        alt="A cube of balls and sticks. At four corners is iron three, and at three of the other corners iron two. Along an edge "
            "come iron two, carbon, nitrogen and iron three. The last corner is empty, and there the three irons next to it hold an "
            "oxygen of water each.")
def prussian_blue_lattice(c):
    page(c, FULL, 2.9)
    atoms, xyz, bonds, words = build()
    assert atoms.count("Fe") == 7 and atoms.count("O") == 3 and atoms.count("C") == atoms.count("N") == 9
    assert math.isclose(FE_C + C_N + 2.04, EDGE, abs_tol=0.01)
    how = {"turn": -22, "tilt": 20, "scale": 0.72, "at": (4.2, 3.7)}
    model(c, atoms, xyz, bonds, words=words, balls=0.8, least=0.15, **how)
    u, v = place([EDGE * (k - 0.5) for k in HOLE], **how)
    c.circle((u, v), 0.36, color=MARK, width=1.0, dash="dashed")
    c.text((8.0, 6.1), r"\strut an empty corner,", pos="right", gap=0, color=MARK, size="footnotesize")
    c.text((8.0, 5.65), r"\strut with water round it", pos="right", gap=0, color=MARK, size="footnotesize")
    for y, words in ((4.3, "II is iron(II), next to carbon."), (3.75, "III is iron(III), next to nitrogen."),
                     (2.8, "One edge is 508 pm long."), (2.25, r"Fe to C 192, C to N 112, N to Fe 204 pm")):
        c.text((8.0, y), r"\strut " + words, pos="right", gap=0, color="mutedtext", size="footnotesize")
