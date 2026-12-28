"""P10, Chapter 7, the lab of the rings. Four strips to cut out. The rings of all strips have the same scale."""

from _p10_07 import INK, page, rect, says, words
from _p10_07_rings import TREES, widths

from chb.figlib import FULL, figure

H = 3.3
COLOURS = "real"
LONG = {n: sum(widths(n)) / 10 for n in TREES}
assert max(LONG.values()) < 13.44, LONG


@figure("p10-07-lab-rings", size=(FULL, H), kind="drawing",
        alt="Four strips K, L, M and N, each with thirty rings, drawn as lines at unequal distances. Strips L, M and N end on the right with a dark edge, the bark. Strip K ends without bark.")
def draw(c):
    page(c, FULL, H)
    for k, n in enumerate("KLMN"):
        x0, y = (13.46 - LONG[n]) / 2, 6.75 - 1.95 * k
        x1 = x0 + LONG[n]
        rect(c, x0, y, x1, y + 1.35, colour="#5B3A1E", width=0.8, fill="#F5E8D0")
        x = x0
        for w in widths(n)[:-1]:
            x += w / 10
            c.segment((x, y), (x, y + 1.35), color="#7A4A1E", width=1.3)
        if TREES[n][2]:
            rect(c, x1 - 0.1, y, x1, y + 1.35, colour=INK, width=0.4, fill=INK)
        c.circle((x0 + 0.42, y + 1.05), 0.21, fill="#ffffff", color=INK, width=0.8, layer=4)
        words(c, x0 + 0.42, y + 1.05, n)
    says(c, 13.35, 0.3, "invented rings")
