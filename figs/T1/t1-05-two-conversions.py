"""T1, Chapter 5, Section 2. Two lines for one plant: round the reactor and round the whole."""

from _t1 import dotted_box, page, words
from _t1_05 import A, S, X, loop

from chb.figlib import FULL, figure

H = 3.2
before = S.total(2) - S[2][A]
fresh = S.total(1) - S[1][A]
used = before - (S.total(3) - S[3][A] - S[3]["NH3"])
assert round(before) == 450 and round(fresh) == 99 and round(used) == 90
assert round(used / before, 2) == 0.2 and round(used / fresh, 2) == 0.91


@figure("t1-05-two-conversions", size=(FULL, H), kind="drawing",
        alt="The loop with two dotted lines. The small one goes round the reactor: 450 mol of nitrogen and hydrogen enter it and 90 are used, a share of 0.20. The large one goes round the whole plant: 99 mol enter it with the fresh gas and 90 are used, a share of 0.91.")
def way(c):
    page(c, FULL, H)
    y = 4.3
    loop(c, y, up=1.75, down=1.35, numbers=(1, 2, 3, 4, 5, 6, 7), x={"in": 0.2, "out": 13.25}, thin=True)
    dotted_box(c, X["react"] - 1.1, y - 0.85, X["react"] + 1.1, y + 0.85)
    dotted_box(c, 1.95, 2.6, 11.55, 7.2)
    words(c, X["react"], y + 1.15, "small line")
    words(c, 3.2, 6.85, "large line")
    for x, title, a, share in ((3.45, "round the reactor", before, "0.20"), (10.0, "round the plant", fresh, "0.91")):
        words(c, x, 1.95, title)
        words(c, x, 1.12, rf"$\dfrac{{90\ \mathrm{{mol\ used}}}}{{{a:.0f}\ \mathrm{{mol\ in}}}} = {share}$")
    words(c, 6.73, 0.27, "in mol of nitrogen and hydrogen together", colour="mutedtext")
