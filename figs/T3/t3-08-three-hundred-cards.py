"""T3, Chapter 8, fig:dgr-three-hundred-cards. The 218 substances of the second table as a wall, one dot for each substance, one row for each line."""

from _t3 import GREY, RIGHT, WRONG, page, says, words
from _t3_08 import table

from chb.figlib import FULL, figure


@figure("t3-08-three-hundred-cards", size=(FULL, 3.6), kind="graph",
        alt="Fourteen rows of dots. At the left of each row four small squares show which signs the substances have: a halogen, a "
            "carbon atom with four neighbours, nitrogen, a ring. Full dots were ready, rings were not. Full dots stand mostly in "
            "the four upper rows, where there is no halogen and no such carbon atom. The rows with a halogen are nearly all rings.")
def views(c):
    page(c, FULL, 3.6)
    import itertools
    rows = [r for r in table() if r["part"] == "test"]
    assert (len(rows), sum(r["ready"] for r in rows)) == (218, 72)
    X0, SIGN = 3.35, (0.55, 1.2, 1.85, 2.5)
    y, step = 7.75, 0.465
    def sign(x, y, yes):
        c.polygon([(x - 0.13, y - 0.13), (x + 0.13, y - 0.13), (x + 0.13, y + 0.13), (x - 0.13, y + 0.13)], fill=GREY if yes else "white", color=GREY, width=0.8)
    for x, t in zip(SIGN, ("Cl", "4 C", "N", "ring")):
        words(c, x, 8.35, t)
    total = 0
    for key in itertools.product((False, True), repeat=4):
        here = [r["ready"] for r in rows if (r["nX"] > 0, r["NssssC"] > 0, r["nN"] > 0, r["nCIR"] > 0) == key]
        if not here:
            continue
        total += len(here)
        for x, yes in zip(SIGN, key):
            sign(x, y, yes)
        for i in range(len(here)):
            full = i < sum(here)
            c.circle((X0 + 0.2 * i, y), 0.075, fill=RIGHT if full else "white", color=RIGHT if full else WRONG, width=1.0)
        y -= step
    assert total == 218 and y > 1.0
    c.circle((0.55, 0.45), 0.09, fill=RIGHT, color=RIGHT)
    words(c, 0.75, 0.45, "ready", pos="right", colour=RIGHT)
    c.circle((2.35, 0.45), 0.09, fill="white", color=WRONG, width=1.0)
    words(c, 2.55, 0.45, "not ready", pos="right", colour=WRONG)
    sign(4.75, 0.45, True)
    words(c, 5.0, 0.45, "has the sign", pos="right")
    says(c, 13.1, 0.45, "counted in the second table")
