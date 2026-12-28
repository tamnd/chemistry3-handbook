"""M2, Chapter 7, fig:rtb-check-four. Four columns with four levels each: which one belongs to the ring of four?"""

from _m2_bands import FULL, chain, figure, ladder, limits, np, page, ring, say

COLUMNS = (("a", [-1.5, -0.5, 0.5, 1.5]), ("b", chain(4)), ("c", ring(4)), ("d", [-2, -1, -1, 0]))
assert [round(sum(v), 6) + 0.0 for _, v in COLUMNS] == [0, 0, 0, -4] and np.allclose(ring(4), [-2, 0, 0, 2])


@figure("m2-07-check-ring-of-four", size=(FULL, 2.3), kind="energy-profile",
        alt="Four columns a to d with four levels each, between dashed lines at alpha plus 2 beta, alpha and alpha minus 2 beta. Column a has four levels at equal "
            "distances. Column b has levels at 1.62 and 0.62 below and above alpha. Column c has one level at the bottom line, two at alpha and one at the top line. "
            "Column d has one at the bottom line, two halfway to alpha and one at alpha.")
def check(c):
    page(c, FULL, 2.3)
    y0, s = 3.35, 1.05
    limits(c, 1.95, 13.2, y0, s)
    for (name, v), x in zip(COLUMNS, (3.4, 6.2, 9.0, 11.8), strict=True):
        ladder(c, x, y0, s, v, w=0.75)
        say(c, x, 0.45, name)
