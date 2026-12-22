"""P2, Chapter 9, fig:buf-three-views-buffer. A buffer takes a proton in, in three views."""

from _p2_08 import CABBAGE, acid_atoms, juice, sticks

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
LEFT, RIGHT = {"CH3COO-": 1, "H3O+": 1}, {"CH3COOH": 1, "H2O": 1}


def view(c, x, y, taken, k=0.92):
    """Ethanoate at (x, y) and an oxonium ion beside it, or ethanoic acid and water when the proton is taken."""
    atoms, bonds = acid_atoms()
    ox, oy = atoms[6][1:]
    hs = [("H", ox + 0.86, oy + 0.44)] if taken else []
    sticks(c, atoms + hs, bonds + ([(6, 7, 1)] if hs else []), at=(x, y), scale=k, moving=(7,) if hs else ())
    wx, wy = x + 4.55, y - 0.35
    water = [("O", 0, 0), ("H", 0.55, 0.78), ("H", 0.55, -0.78)] + ([] if taken else [("H", -0.96, 0)])
    sticks(c, water, [(0, i, 1) for i in range(1, len(water))], at=(wx, wy), scale=k, moving=() if taken else (3,))
    if not taken:
        c.label((x + k * ox + 0.72, y + k * oy - 0.1), "-", pos="center")
        c.label((wx + 0.72, wy), "+", pos="center")


@figure("p2-09-three-views-buffer", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="Three views, before above and after below. What you see: a violet cup, and after some drops of acid still a "
            "violet cup. What the particles do: the marked proton of an oxonium ion goes to an ethanoate ion. What the "
            "symbols say: CH3COO minus and H3O plus give CH3COOH and H2O.")
def three_views_buffer(see, do, symbols):
    ch.three_views(see, do, symbols, height=10.4)
    ch.conserved(LEFT, RIGHT)
    for y, words in ((5.9, "juice and buffer"), (0.9, "after some acid")):
        juice(see, 3.2, y + 0.55, 3.0, 3.0, CABBAGE["purple"])
        see.text((4.7, y - 0.15), words)
    view(do, 3.0, 7.9, False)
    view(do, 3.0, 2.9, True)
    see.arrow((4.7, 5.3), (4.7, 4.6), color="muted")
    do.arrow((5, 5.55), (5, 4.75), color="muted")
    left, right = ch.equation(LEFT, RIGHT, arrow="\\rightleftharpoons").split("\\rightleftharpoons")
    symbols.label((5, 7.9), left, pos="center")
    symbols.label((5, 5.2), "\\rightleftharpoons", pos="center")
    symbols.label((5, 2.7), right, pos="center")
