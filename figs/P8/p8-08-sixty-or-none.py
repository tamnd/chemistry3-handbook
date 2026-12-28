"""P8, Chapter 8: the share of the soap in balls for groups of 5, 20 and 60."""

from _p8_08 import EDGE, FULL, HEAD, SEAT, curve, figure, free, page, plot, says, words

SHARE = {n: 100 * (1 - free(16, n) / 16) for n in (5, 20, 60)}
assert all(abs(v - 50) < 0.01 for v in SHARE.values())


@figure("p8-08-sixty-or-none", size=(FULL, 3.1), kind="graph",
        alt="The percent of the soap in balls against all the soap from 0 to 40 millimoles per litre. For groups of sixty the line stays "
            "at zero up to nearly 8 and then turns up in a sharp corner. For twenty the corner is rounder. For five there is no corner: "
            "the line rises slowly from about 3 on. All three pass 50 percent at 16.")
def share(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.4, 1.5, 11.0, 6.7), (0, 40), (0, 85), (0, 8, 16, 24, 32, 40), (0, 25, 50, 75), "all the soap, mmol/L", "percent of the soap in balls", grid=True)
    for n, ink, dash in ((5, SEAT, "dotted"), (20, HEAD, "dashed"), (60, EDGE, "solid")):
        curve(c, at, lambda t, n=n: 100 * (1 - free(t, n) / t), 0.05, 40, ink, 2.0, dash, n=240)
    for n, ink, y in ((60, EDGE, 81.5), (20, HEAD, 76), (5, SEAT, 70.5)):
        words(c, 11.1, at(0, y)[1], f"groups of {n}", pos="right", colour=ink)
    says(c, 13.3, 0.35, "computed")
