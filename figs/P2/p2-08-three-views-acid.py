"""P2, Chapter 8, fig:pro-three-views-acid. Vinegar in cabbage juice, in three views."""

from _p2_08 import CABBAGE, acid_atoms, juice, sticks

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LEFT, RIGHT = {"CH3COOH": 1, "H2O": 1}, {"CH3COO-": 1, "H3O+": 1}


def view(c, x, y, given, k=0.92):
    """The acid at (x, y) with the proton, or without it, and a water molecule beside it."""
    atoms, bonds = acid_atoms()
    ox, oy = atoms[6][1:]
    hs = [("H", ox + 0.86, oy + 0.44)] if not given else []
    sticks(c, atoms + hs, bonds + ([(6, 7, 1)] if hs else []), at=(x, y), scale=k, moving=(7,) if hs else ())
    wx, wy = x + 4.55, y - 0.35
    water = [("O", 0, 0), ("H", 0.55, 0.78), ("H", 0.55, -0.78)] + ([("H", -0.96, 0)] if given else [])
    sticks(c, water, [(0, i, 1) for i in range(1, len(water))], at=(wx, wy), scale=k, moving=(3,) if given else ())
    if given:
        c.label((x + k * ox + 0.72, y + k * oy - 0.1), "-", pos="center")
        c.label((wx + 0.72, wy), "+", pos="center")


@figure("p2-08-three-views-acid", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="Three views, before above and after below. What you see: a purple cup, then a red cup. What the particles "
            "do: the marked proton sits on ethanoic acid beside a water molecule, then it sits on the water. What the "
            "symbols say: CH3COOH and H2O give CH3COO minus and H3O plus.")
def three_views_acid(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.4)
    ch.conserved(LEFT, RIGHT)
    for y, colour, words in ((5.9, "purple", "juice"), (0.9, "red", "juice and vinegar")):
        juice(see, 3.2, y + 0.55, 3.0, 3.0, CABBAGE[colour])
        see.text((4.7, y - 0.15), words)
    view(do, 3.0, 7.9, False)
    view(do, 3.0, 2.9, True)
    for c in (see, do):
        c.arrow((5, 5.55), (5, 4.75), color="muted")
    left, right = ch.equation(LEFT, RIGHT, arrow="\\rightleftharpoons").split("\\rightleftharpoons")
    symbols.label((5, 7.9), left, pos="center")
    symbols.label((5, 5.2), "\\rightleftharpoons", pos="center")
    symbols.label((5, 2.7), right, pos="center")
