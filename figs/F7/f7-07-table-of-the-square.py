"""F7, Chapter 7, fig:apt-square-table. The table of the flat square, with the tool that gave each row."""

from _f7_07 import ROWS, blocks, page, table

from chb.figlib import FULL, figure

TOOLS = ("ones", r"$+$ for $C_4$, $-$ for $C_2'$", r"$-$ for $C_4$, $+$ for $C_2'$", r"$-$ for $C_4$, $-$ for $C_2'$", r"$x$ and $y$, the turns only")


@figure("f7-07-table-of-the-square", size=(FULL, 3.1), kind="drawing",
        alt="The table of D4h with ten rows and ten columns in four blocks. Three blocks are blue and equal, and the one at the lower right is orange and has the opposite signs. Beside the first five rows stands their tool: ones, then the three other choices of a sign for C4 and for C2 prime, then x and y, the turns only. Beside the u rows stands: the same five, with a minus for i. Beside the last row, Eu, stands: x and y are here.")
def square_table(c):
    page(c, FULL, 3.1)
    turns = list(ROWS["C4v"].values())
    assert [ROWS["D4h"][r][:5] for r in list(ROWS["D4h"])[:5]] == turns
    x, y, w, h, first = 0.1, 7.5, 0.83, 0.64, 0.95
    blocks(c, x, y, 5, w, h, first)
    right, _ = table(c, x, y, "D4h", w=w, h=h, first=first, more=False)
    for k, word in enumerate(TOOLS):
        c.text((right + 0.15, y - (k + 1.5) * h), word, pos="right", gap=0, size="small")
    c.path([(right + 0.15, y - 6.1 * h), (right + 0.35, y - 6.1 * h), (right + 0.35, y - 10.9 * h), (right + 0.15, y - 10.9 * h)], color="muted", width=0.9)
    c.text((right + 0.5, y - 8.1 * h), "the same five,", pos="right", gap=0, size="small")
    c.text((right + 0.5, y - 8.9 * h), "with a minus for $i$", pos="right", gap=0, size="small")
    c.text((right + 0.5, y - 10.5 * h), "$x$ and $y$ are here", pos="right", gap=0, size="small")
