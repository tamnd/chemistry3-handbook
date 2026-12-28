"""P8, Chapter 8: the share of the soap in balls for groups of ten and of sixty."""

from _p8_08 import EDGE, HEAD, curve, figure, free, page, plot, says, solve, words

W = 12.6


def share(total, n):
    return 100 * (1 - free(total, n) / total)


assert round(solve(lambda t: share(t, 10) - 5, 3, 16), 2) == 6.07 and round(solve(lambda t: share(t, 60) - 5, 3, 16), 2) == 8.01
assert round(share(16, 10)) == round(share(16, 60)) == 50


@figure("p8-08-problem-ten", size=(W / 2.54, 3.3), kind="graph",
        alt="The share of the soap in balls in percent against the total from 0 to 20 millimoles per litre. For groups of ten the curve leaves zero "
            "gently at about 5 and passes 5 percent at 6. For groups of sixty it stays at zero until nearly 8 and then rises with a corner. "
            "Both pass 50 percent at 16.")
def ten(c):
    page(c, W / 2.54, 3.3)
    at = plot(c, (1.5, 1.45, 11.9, 7.0), (0, 20), (0, 65), range(0, 21, 2), (5, 20, 35, 50, 65), "soap in all, mmol/L", "in balls, percent", grid=True)
    for x in range(2, 21, 2):
        c.segment(at(x, 0), at(x, 65), color="light", width=0.6, layer=0)
    curve(c, at, lambda t: share(t, 60), 0.5, 20, EDGE, 1.8, n=300)
    curve(c, at, lambda t: share(t, 10), 0.5, 20, HEAD, 1.8, "dashed", n=300)
    words(c, at(9.8, 0)[0], at(0, 12)[1], "groups of 60", pos="right", colour=EDGE)
    words(c, at(7.6, 0)[0], at(0, 27)[1], "groups of 10", pos="left", colour=HEAD)
    says(c, 12.2, 0.3, "computed")
