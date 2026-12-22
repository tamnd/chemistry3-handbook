"""S13, Chapter 7, fig:roo-address-of-germanium. From the configuration to the row, the block and the group."""

from _s13 import page
from _s13_07 import SUB
from _s13_tags import part

from chb.figlib import FULL, figure


@figure("s13-07-address-of-germanium", size=(FULL, 1.85), kind="drawing",
        alt="The signs Ar in brackets, 3d10 4s2 4p2 in large letters. Lines lead from the 4 of 4s and of 4p to the words highest shell 4, so row 4. A line "
            "from the p leads to last subshell p, so p block. The two small numbers of 4s2 and 4p2 lead to 2 + 2 = 4 outer electrons, so group 14.")
def address(c):
    page(c, FULL, 1.85)
    y = 2.35
    c.label((2.3, y), r"[\mathrm{Ar}]", pos="center", size="Huge")
    at = {}
    for n, l, k, x in ((3, "d", 10, 4.3), (4, "s", 2, 6.75), (4, "p", 2, 8.95)):
        c.label((x, y), str(n), pos="center", size="Huge")
        c.label((x + 0.44, y), rf"\mathrm{{{l}}}", pos="center", size="Huge", color=SUB[l])
        c.label((x + (1.0 if k == 10 else 0.86), y + 0.36), str(k), pos="center", size="Large")
        at[l] = x
    s, p = at["s"], at["p"]
    top = (7.0, y + 1.5)
    for q in (s, p):
        part(c, (q, y), "", top, gap=0.45)
    c.text((top[0], top[1] + 0.05), r"highest shell 4: \textbf{row 4}", pos="above", gap=2)
    part(c, (p + 0.44, y), r"last filled: p, so \textbf{p block}", (11.0, y + 0.95), gap=0.45, pos="above", colour=SUB["p"])
    low = (7.85, y - 1.15)
    for q in (s, p):
        part(c, (q + 0.86, y + 0.36), "", low, gap=0.3)
    c.text((low[0], low[1] - 0.05), r"2 + 2 = 4 outer electrons: \textbf{group 14}", pos="below", gap=2)
