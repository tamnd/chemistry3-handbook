"""F7, Chapter 5, fig:mtx-atoms-change. Three atoms with letters before and after a move, and the square that tells the move."""

from _f7 import MIRROR, TURN, around, page
from _f7_05 import ATOM, DARK, PLACE, TEX, colour, moved, polar, tiles

from chb.figlib import FULL, elements, figure


def atoms(c, at, letters, r=0.95):
    for a in PLACE:
        c.segment(at, polar(r, a, at), width=1.2)
    elements.atom(c, at, "N", 0.24)
    for k, a in enumerate(PLACE):
        p = polar(r, a, at)
        c.circle(p, 0.25, color=DARK, fill="white", width=1.2)
        c.text(p, letters[k], size="small")
        c.text(polar(r + 0.47, a, at), str(k + 1), size="small", color="mutedtext")


@figure("f7-05-atoms-change-places", size=(FULL, 2.9), kind="drawing",
        alt="Two rows. Three hydrogen atoms with the letters a, b, c stand on the places 1, 2, 3 round a nitrogen atom. After C 3 the letters on 1, 2, 3 are c, a, b, and the square has a filled box in column 1 at row 2, in column 2 at row 3 and in column 3 at row 1. After sigma 1 the letters are a, c, b, and the filled boxes are column 1 row 1, column 2 row 3 and column 3 row 2.")
def change(c):
    page(c, FULL, 2.9)
    for x, words in ((1.9, "before"), (6.6, "after")):
        c.text((x, 7.0), words)
    c.text((11.2, 7.0), "from")
    for k, name in enumerate(("C3", "s1")):
        y = 5.0 - 3.3 * k
        if name == "s1":
            c.segment((0.5, y), (2.8, y), color=MIRROR, width=1.3, dash="dashed")
        atoms(c, (1.9, y), "abc")
        after = moved("abc", name)
        atoms(c, (6.6, y), after)
        for j, letter in enumerate("abc"):
            assert ATOM[name][after.index(letter), j] == 1
        c.arrow((3.65, y), (4.85, y), color=colour(name), width=1.5)
        c.label((4.25, y + 0.38), TEX[name], pos="center", color=colour(name))
        if name == "C3":
            around(c, (1.9, y), 0.55, 8, 104, TURN)
        tiles(c, (11.2, y), ATOM[name], 0.62, heads=("1", "2", "3"), side=("1", "2", "3"))
        c.text((9.35, y), "to")
