"""I2, Chapter 2, fig:lig-hexol. The hexol ion from the record 1525674, without hydrogen. Four cobalt ions, six oxygen and twelve nitrogen atoms."""

import math

from _i2_02 import HUE, page, places, space

from chb.figlib import FULL, figure
from chb.figlib import table as tb

INNER, OUTER = "#B91C1C", "#475569"
TURN, TILT, SCALE = 6, -2, 0.0078


def parts():
    """The atoms, turned so that the four cobalt ions lie nearly in the page, and the sticks."""
    seen, atoms, kinds = set(), [], []
    for element, name, _, (x, y, z) in places(1525674):
        if name in seen:
            continue
        seen.add(name)
        colour = {"Co": INNER if name == "Co1" else OUTER}.get(element) or HUE[element]
        atoms.append(((x, z, -y), element, colour, {"Co": 0.36, "O": 0.28, "N": 0.26}[element]))
        kinds.append(element)
    sticks = [(i, j, HUE["O"] if kinds[j] == "O" else "ink") for i, a in enumerate(kinds) for j, b in enumerate(kinds)
              if a == "Co" and b != "Co" and math.dist(atoms[i][0], atoms[j][0]) < 215]
    return atoms, sticks, kinds


@figure("i2-02-hexol-parts", size=(FULL, 3.4), aspect="auto", kind="molecule-3d",
        alt="A cobalt ion in the middle, joined through pairs of oxygen atoms to three outer cobalt ions. Each outer cobalt has four nitrogen atoms as "
            "well. A table counts the parts: one inner cobalt, three outer cobalt, six oxygen, twelve nitrogen, and 24 places at the cobalt ions.")
def hexol_parts(c):
    page(c, FULL, 3.4)
    atoms, sticks, kinds = parts()
    assert [kinds.count(k) for k in ("Co", "O", "N")] == [4, 6, 12] and len(sticks) == 24
    space(c, (4.35, 4.2), atoms, sticks, TURN, TILT, SCALE)
    t = tb.Table(c, [["cobalt in the middle", "1"], ["cobalt outside", "3"], ["oxygen, each on two", "6"], ["nitrogen", "12"]],
                 head=["what you can count", ""], height=0.74, widths=[3.5, 0.9], at=(8.85, 6.3), align=["left", "right"])
    t.tint(row=0, color=INNER, k=0.88)
    t.tint(row=2, color=HUE["O"], k=0.88)
