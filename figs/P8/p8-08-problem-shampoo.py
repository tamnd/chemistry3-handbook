"""P8, Chapter 8: the cmc of a mixture of two surfactants that do not mind each other."""

from _p8_08 import CMC, EDGE, FULL, curve, figure, page, plot, says, words

SECOND = 0.19


def mixed(percent):
    b = percent / 100
    return 1 / ((1 - b) / CMC + b / SECOND)


assert round(mixed(25), 2) == 0.71


@figure("p8-08-problem-shampoo", size=(FULL, 3.2), kind="graph",
        alt="The cmc of the mixture, on a scale of factors, against the share of the second soap from 0 to 100 percent. It starts at 8.2 millimoles "
            "per litre, falls very steeply to 1.6 at 10 percent, and then slowly to 0.19 at 100 percent.")
def shampoo(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.5, 1.45, 12.7, 6.9), (0, 104), (0.1, 10), (0, 25, 50, 75, 100), (0.1, 0.2, 0.5, 1, 2, 5, 10), "share of the second soap, percent",
              "cmc, mmol/L", grid=True, logy=True)
    for x in (25, 50, 75, 100):
        c.segment(at(x, 0.1), at(x, 10), color="light", width=0.6, layer=0)
    curve(c, at, mixed, 0, 100, EDGE, 1.8, n=400)
    for x in (0, 100):
        c.point(at(x, mixed(x)), color=EDGE, r=3)
    words(c, at(1, CMC)[0] + 0.3, at(1, 7.5)[1], "only our guide: 8.2", pos="right", colour=EDGE)
    words(c, at(98, 1)[0], at(1, 0.37)[1], "only the second: 0.19", pos="left", colour=EDGE)
    says(c, 13.0, 0.3, "computed")
