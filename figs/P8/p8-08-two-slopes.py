"""P8, Chapter 8: the cmc against the length of the tail for one family with a charge and two families without."""

import math

from _p8_08 import CHAINS, EDGE, FULL, OILEDGE, PLAIN, SEAT, curve, dot, figure, fit, mark, page, plot, says, words

SUGAR = {n: v for h, n, v in PLAIN if h == "glucoside"}
ETHER = {n: v for h, n, v in PLAIN if h == "ether"}
LINES = [fit([(n, math.log10(v)) for n, v in d.items()]) for d in (CHAINS, SUGAR, ETHER)]
assert [round((d[8] / d[12]) ** 0.25, 2) for d in (CHAINS, SUGAR, ETHER)] == [1.99, 3.39, 3.27]


@figure("p8-08-two-slopes", size=(FULL, 3.4), kind="graph",
        alt="The cmc against the number of carbons for three families, on a scale of factors of ten. The sulfates, with a charge, fall "
            "gently from 136 at 8 carbons to 0.52 millimoles per litre at 16. The sugar heads fall steeply from 25 at 8 carbons to 0.19 "
            "at 12, and the ether heads from 9.9 to 0.087. These two lines run side by side.")
def slopes(c):
    page(c, FULL, 3.4)
    at = plot(c, (1.6, 1.7, 12.8, 7.3), (7, 17), (0.03, 300), (8, 10, 12, 14, 16), (0.1, 1, 10, 100), "carbons in the tail", "cmc, mmol/L",
              grid=True, logy=True)
    for (s, h), colour, end in zip(LINES, (EDGE, SEAT, OILEDGE), (16.6, 13, 12.7), strict=True):
        curve(c, at, lambda n, s=s, h=h: 10 ** (h + s * n), 7.4, end, colour, 1.5)
    for n, v in CHAINS.items():
        dot(c, at(n, v), r=3.2)
    for n, v in SUGAR.items():
        mark(c, at(n, v), SEAT, 0.1)
    for n, v in ETHER.items():
        dot(c, at(n, v), colour=OILEDGE, r=2.8)
    x, y = at(12.4, 9)
    words(c, x, y + 0.6, ["with a charge: sulfates", "2 for each link"], pos="right", colour=EDGE)
    x, y = at(12.6, 0.17)
    words(c, x, y + 0.2, ["no charge: sugar", "3.4 for each link"], pos="right", colour=SEAT)
    x, y = at(11.1, 0.1)
    words(c, x - 0.75, y + 0.55, ["no charge: ether", "3.3 for each link"], pos="left", colour=OILEDGE)
    says(c, 12.9, 0.25, "measured, sulfates at 40 °C, the others at 25 °C")
