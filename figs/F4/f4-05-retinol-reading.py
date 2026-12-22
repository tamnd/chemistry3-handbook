"""F4, Chapter 5, fig:ske-retinol. Retinol from the ring to the end, with a number at each fifth carbon of the path."""

from _f4_skel import COUNT, MARK, centred, page

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
RETINOL = molecules.structure("structures/retinol.yaml")
assert RETINOL.formula == "C20H30O"
# the order of the count: the ring from the double line round, then the three branches of the ring, then the chain with its branches
ORDER = [2, 3, 16, 19, 20, 21, 1, 17, 18, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
assert sorted(ORDER) == [n for n in range(1, 22) if RETINOL.atoms[n - 1].symbol == "C"]


@figure("f4-05-retinol-reading", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="The skeleton of retinol: a ring of six with one double line and three branches, then a zigzag chain with four double lines and two "
            "branches that ends in OH. Each carbon has a dot, and the fifth, tenth, fifteenth and twentieth carbon of the count carry their numbers.")
def retinol_reading(c):
    page(c, FULL, 1.9)
    d = centred(c, (6.7, 2.4), lambda cc, at: molecules.skeletal(cc, RETINOL, at, 0.95))
    for k, n in enumerate(ORDER):
        five = (k + 1) % 5 == 0
        c.circle(d.atom(n), 0.2 if five else 0.08, n=30, fill=COUNT if five else MARK, color="white", width=0.8)
        if five:
            c.text(d.atom(n), rf"\small {k + 1}", color="white")
