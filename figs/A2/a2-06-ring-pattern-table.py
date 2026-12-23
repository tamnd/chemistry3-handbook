"""A2, Chapter 6, fig:cnm-ring-table. The kinds of ring atoms for two equal groups R, for two different groups R and S and for one group, counted from
the turns and mirrors of the hexagon."""

from _a2 import page
from _a2_06 import lines, ring, words

from chb.figlib import FULL, figure

H = 3.35
TOP = (("R", "R", "", "", "", ""), ("R", "", "R", "", "", ""), ("R", "", "", "R", "", ""), ("R", "", "", "", "", ""))
LOW = (("R", "S", "", "", "", ""), ("R", "", "S", "", "", ""), ("R", "", "", "S", "", ""))
HEADS = ("1,2 (ortho)", "1,3 (meta)", "1,4 (para)", "one group")


@figure("a2-06-ring-pattern-table", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Seven benzene rings with a letter for the kind of each ring atom. Two equal groups in the places 1,2, 1,3 and 1,4 give 3, 4 and 2 kinds. Two different groups give 6, 6 and 4. One group gives 4.")
def table(c):
    page(c, FULL, H)
    for k, head in enumerate(HEADS):
        words(c, 1.9 + 3.3 * k, 8.15, rf"\textbf{{{head}}}")
    for row, (y, want) in zip((TOP, LOW), ((6.05, (3, 4, 2, 4)), (2.15, (6, 6, 4))), strict=True):
        for k, groups in enumerate(row):
            x = 1.9 + 3.3 * k
            n = len(ring(c, x, y, 0.85, groups, rdisc=0.18))
            assert n == want[k]
            words(c, x, y - 1.92, f"{n} lines")
    lines(c, 11.8, 2.75, ("R and S are", "two different", "groups"), "mutedtext")
