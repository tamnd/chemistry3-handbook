"""S13, Chapter 7, fig:roo-how-to-write-it. The configuration of sodium with a line to each kind of sign."""

from _s13 import page
from _s13_07 import SUB
from _s13_tags import part

from chb.figlib import FULL, figure

PARTS = (("1", "s", 2), ("2", "s", 2), ("2", "p", 6), ("3", "s", 1))


@figure("s13-07-how-to-write-it", size=(FULL, 1.6), kind="drawing",
        alt="The signs 1s2 2s2 2p6 3s1 in large letters, for sodium. Lines lead from the 2 of 2p6 to the words number of the shell, from the p to form of "
            "the cloud, and from the small raised 6 to electrons in this subshell. Under the signs the sum 2 + 2 + 6 + 1 = 11.")
def signs(c):
    page(c, FULL, 1.6)
    x, y = 2.3, 1.75
    for k, (n, l, held) in enumerate(PARTS):
        q = x + 2.35 * k
        c.label((q, y), n, pos="center", size="Huge")
        c.label((q + 0.42, y), rf"\mathrm{{{l}}}", pos="center", size="Huge", color=SUB[l])
        c.label((q + 0.83, y + 0.36), str(held), pos="center", size="Large")
        c.label((q + 0.42, 0.62), str(held), pos="center", size="large")
        if k:
            c.label((q - 0.75, 0.62), "+", pos="center", size="large")
    c.label((x + 2.35 * 3 + 1.2, 0.62), "= 11", pos="center", size="large")
    c.text((1.95, 0.62), "electrons:", pos="left")
    q = x + 2.35 * 2
    part(c, (q, y), "number of the shell", (q - 1.6, y + 1.55), gap=0.42, pos="left")
    part(c, (q + 0.42, y), "form of the cloud", (q + 0.42, y + 1.75), gap=0.42, pos="above", colour=SUB["p"])
    part(c, (q + 0.83, y + 0.36), "electrons in this subshell", (q + 1.9, y + 1.45), gap=0.3, pos="right")
