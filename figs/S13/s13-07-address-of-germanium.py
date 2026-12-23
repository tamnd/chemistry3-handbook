"""S13, Chapter 7, fig:roo-address-of-germanium. From the configuration to the row, the block and the group."""

from _s13 import page
from _s13_07 import SUB
from _s13_tags import part

from chb.figlib import FULL, figure


@figure("s13-07-address-of-germanium", size=(FULL, 1.85), kind="drawing",
        alt="The signs Ar in brackets, 3d10 4s2 4p2 in large letters. Lines lead from the 4 of 4s and of 4p to the words highest shell 4, row 4. A line "
            "from the p leads to last electron, p block. The two small numbers of 4s2 and 4p2 lead to 2 + 2 = 4 outer electrons, group 14.")
def address(c):
    page(c, FULL, 1.85)
    y = 2.3
    c.label((2.3, y), r"[\mathrm{Ar}]", pos="center", size="Huge")
    at = {}
    for n, l, k, x in ((3, "d", 10, 4.3), (4, "s", 2, 6.75), (4, "p", 2, 8.95)):
        c.label((x, y), str(n), pos="center", size="Huge")
        c.label((x + 0.5, y), rf"\mathrm{{{l}}}", pos="center", size="Huge", color=SUB[l])
        c.label((x + (1.1 if k == 10 else 0.95), y + 0.36), str(k), pos="center", size="Large")
        at[l] = x
    s, p = at["s"], at["p"]
    top = (8.8, y + 1.55)
    for q in (s, p):
        part(c, (q + 0.95, y + 0.36), "", top, gap=0.3)
    c.text(top, r"2 + 2 = 4 outer electrons: \textbf{group 14}", pos="above", gap=2)
    low = (7.0, y - 1.3)
    for q in (s, p):
        part(c, (q, y), "", low, gap=0.48)
    c.text((low[0] - 0.2, low[1]), r"highest shell 4: \textbf{row 4}", pos="below", gap=2)
    part(c, (p + 0.5, y), r"last electron: \textbf{p block}", (11.0, y - 1.3), gap=0.5, pos="below", colour=SUB["p"])
