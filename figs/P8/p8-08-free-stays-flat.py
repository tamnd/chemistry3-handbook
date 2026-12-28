"""P8, Chapter 8: single molecules and soap in balls against all the soap."""

from _p8_08 import CMC, EDGE, FULL, HEAD, SEAT, charged, curve, figure, free, page, plot, says, words


@figure("p8-08-free-stays-flat", size=(FULL, 3.1), kind="graph",
        alt="A graph against all the soap from 0 to 40 millimoles per litre. The line for single molecules rises to 8 and then stays "
            "level. The line for soap in balls lies at zero up to 8 and then rises to 32. A dashed line for a head with a charge rises to "
            "8.2 and then falls slowly to 5.2.")
def flat(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.2, 1.5, 10.6, 6.7), (0, 40), (0, 34), (0, 8, 16, 24, 32, 40), (0, 8, 16, 24, 32), "all the soap, mmol/L", "mmol/L", grid=True)
    curve(c, at, free, 0.01, 40, EDGE, 2.2, n=200)
    curve(c, at, lambda t: t - free(t), 0.01, 40, HEAD, 2.2, n=200)
    curve(c, at, charged, CMC, 40, SEAT, 1.8, "dashed", n=120)
    words(c, at(40, 32)[0] + 0.15, at(40, 32)[1], "in balls", pos="right", colour=HEAD)
    words(c, at(40, 8.6)[0] + 0.15, at(40, 9.3)[1], "single", pos="right", colour=EDGE)
    words(c, at(40, 5)[0] + 0.15, at(40, 4.2)[1], ["single, with", "charged heads"], pos="right", colour=SEAT)
    says(c, 13.3, 0.35, "computed")
