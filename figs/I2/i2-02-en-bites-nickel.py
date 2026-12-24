"""I2, Chapter 2, fig:lig-en-bites. The ion [Ni(en)3]2+ in space, from the record 2300357 (293 K), without hydrogen."""

import math

from _i2_02 import bites, page, places, space, turned

from chb.figlib import FULL, figure
from chb.figlib import table as tb

GREY, LIT, NICKEL = "#64748B", "#2563EB", "#3E7D5A"
TURN, TILT, SCALE = -20, 24, 0.0099


def parts():
    """The atoms with nickel first, the sticks, and the numbers of the two nitrogen atoms of the ligand in colour."""
    rows = places(2300357)
    atoms, sticks = [((0, 0, 0), "Ni", NICKEL, 0.44)], []
    for element, _, ring, p in rows:
        atoms.append((p, element, LIT if ring == "36" else GREY, 0.33 if element == "N" else 0.27))
    for i, (e, _, ring, p) in enumerate(rows, 1):
        if e == "N":
            sticks.append((0, i, "ink"))
        for j, (g, _, other, q) in enumerate(rows, 1):
            if i < j and ring == other and {e, g} != {"N"} and math.dist(p, q) < 170:
                sticks.append((i, j, LIT if ring == "36" else GREY))
    bitten = [i for i, (e, _, ring, _) in enumerate(rows, 1) if e == "N" and ring == "36"]
    return atoms, sticks, bitten


@figure("i2-02-en-bites-nickel", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="A nickel ion with six nitrogen atoms, held by three ligands of two nitrogen and two carbon atoms each. One ligand is blue, with a broken "
            "line between its two nitrogen atoms. A table beside it: nickel to nitrogen 213.2 pm, nitrogen to nitrogen 279.6 pm, the bite 81.9 "
            "degrees, nickel to the next carbon 294 pm.")
def en_bites_nickel(c):
    page(c, FULL, 2.9)
    d, angle, apart = bites(2300357)
    atoms, sticks, bitten = parts()
    far = min(math.hypot(*p) for p, word, *_ in atoms if word == "C")
    assert [round(x, 1) for x in (d, angle, apart)] == [213.2, 81.9, 279.6] and abs(far - 293.6) < 0.15
    assert len(sticks) == 6 + 9
    spot = space(c, (3.9, 3.55), atoms, sticks, TURN, TILT, SCALE)
    p, q = (spot[k] for k in bitten)
    c.segment(p, q, color=LIT, width=1.6, dash="dashed")
    assert turned(atoms[bitten[0]][0], TURN, TILT)[2] is not None
    t = tb.Table(c, [["nickel to a nitrogen", "213.2 pm"], ["nitrogen to nitrogen", "279.6 pm"], ["the bite, N-Ni-N", r"81.9$^\circ$"],
                     ["nickel to a carbon", "294 pm"]], head=["in the crystal", ""], height=0.78, widths=[3.7, 1.95], at=(7.6, 5.75),
                 align=["left", "right"])
    t.tint(row=2, color=LIT, k=0.86)
    c.text((7.75, 1.2), r"\strut hydrogen atoms are left out", pos="right", gap=0, color="mutedtext")
