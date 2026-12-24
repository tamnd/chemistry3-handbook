"""F7, Chapter 7, fig:apt-octahedron. The hundred numbers of the octahedron in four blocks."""

from _f7_07 import ROWS, blocks, page, table

from chb.figlib import FULL, figure


@figure("f7-07-table-of-the-octahedron", size=(FULL, 3.1), kind="drawing",
        alt="The table of Oh with ten rows and ten columns in four blocks. The block at the upper left has the numbers of the 24 turns. Two more blue blocks repeat it, and the orange block at the lower right has the opposite signs. The last two columns say that the arrows x, y and z are in T1u, and the d functions in Eg and T2g.")
def octahedron_table(c):
    page(c, FULL, 3.1)
    assert [ROWS["Oh"][r][:5] for r in list(ROWS["Oh"])[:5]] == list(ROWS["O"].values()) and len(ROWS["Oh"]) == 10
    x, y, w, h, first = 0.05, 7.5, 0.81, 0.64, 0.95
    blocks(c, x, y, 5, w, h, first)
    table(c, x, y, "Oh", w=w, h=h, first=first, turns=False, size="small")
