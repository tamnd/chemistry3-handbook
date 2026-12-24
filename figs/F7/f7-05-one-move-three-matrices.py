"""F7, Chapter 5, fig:mtx-three-answers. The mirror sigma 1 of ammonia for three questions."""

from _f7 import MIRROR, page
from _f7_05 import ATOM, DARK, NINE, TEX, TWO, ammonia, cross_axes, polar, tiles

from chb.figlib import FULL, figure

COLUMNS = ((5.0, TWO, 0.75, 0, "the arrows x and y"), (8.2, ATOM, 0.6, 0, "the atoms"), (11.6, NINE, 0.33, 3, "three arrows on each H"))


@figure("f7-05-one-move-three-matrices", size=(FULL, 2.3), kind="drawing",
        alt="Left, ammonia from above with the mirror line of sigma 1 through the atom on place 1. Then three squares of coloured boxes for this one move. For the arrows x and y the square has 4 numbers, for the three hydrogen atoms 9, and for three arrows on each hydrogen atom 81.")
def three(c):
    page(c, FULL, 2.3)
    at = (1.65, 2.8)
    cross_axes(c, at, 0.01, names=("", ""))
    c.segment(polar(1.4, 180, at), polar(1.25, 0, at), color=MIRROR, width=1.4, dash="dashed")
    ammonia(c, at, 0.95, 0, 0.23, letters=True)
    c.label((at[0], 5.2), TEX["s1"], pos="center", color=MIRROR)
    for x, source, cell, blocks, words in COLUMNS:
        m = source["s1"]
        tiles(c, (x, 2.8), m, cell, blocks=blocks)
        c.text((x, 5.2), words, size="small")
        c.text((x, 0.65), f"{m.size} numbers", size="small", tick=True)
    assert [s["s1"].size for _, s, _, _, _ in COLUMNS] == [4, 9, 81] and DARK
