"""P8, Chapter 8: three straight lines, each full where there are measured points and dashed where it is only drawn on."""

import math

from _p8_08 import A, B, CHAINS, EDGE, FULL, HEAD, LEFT, SEAT, curve, dot, figure, page, plot, says, words

assert round(LEFT[1], 1) == 75.9 and round(3.12 * 30 ** 0.6) == 24 and round(1000 * 10 ** (A + 11 * B)) == 17


@figure("p8-08-problem-three-windows", size=(FULL, 2.9), kind="graph",
        alt="Three graphs. Ann: the tension against the soap; a full line from 4.9 to 7.8 millimoles per litre goes on dashed to 1, where it reads "
            "75.9. Ben: the cmc against the salt; a full line from 30 to 400 goes on dashed to 1, where it reads 24. Chi: the cmc against the "
            "number of carbons; a full line from 8 to 16, and she reads it at 11.")
def windows(c):
    page(c, FULL, 2.9)
    # Ann
    at = plot(c, (0.95, 1.6, 4.15, 5.9), (0.8, 12), (30, 80), (1, 3, 10), (40, 60, 80), "soap, mmol/L", "", logx=True)
    line = lambda v: LEFT[1] + LEFT[0] * math.log10(v)  # noqa: E731
    curve(c, at, line, 4.91, 7.8, EDGE, 2.0, log=True)
    curve(c, at, line, 1, 4.91, EDGE, 1.4, "dashed", log=True)
    c.circle(at(1, line(1)), 0.14, color=HEAD, width=1.5)
    words(c, 2.55, 6.8, "Ann: tension, mN/m")
    # Ben
    at = plot(c, (5.45, 1.6, 8.6, 5.9), (0.7, 700), (0.3, 40), (1, 10, 100), (1, 10), "salt, mmol/L", "", logx=True, logy=True)
    line = lambda v: 3.12 * (v / 30) ** -0.6  # noqa: E731
    curve(c, at, line, 30, 400, SEAT, 2.0, log=True)
    curve(c, at, line, 1, 30, SEAT, 1.4, "dashed", log=True)
    c.circle(at(1, line(1)), 0.14, color=HEAD, width=1.5)
    words(c, 7.0, 6.8, "Ben: cmc, mmol/L")
    # Chi
    at = plot(c, (9.95, 1.6, 13.0, 5.9), (7, 17), (0.3, 300), (8, 12, 16), (1, 10, 100), "carbons", "", logy=True)
    line = lambda n: 1000 * 10 ** (A + B * n)  # noqa: E731
    curve(c, at, line, 8, 16, EDGE, 2.0)
    for n, v in CHAINS.items():
        dot(c, at(n, v), r=2.4)
    c.circle(at(11, line(11)), 0.14, color=HEAD, width=1.5)
    words(c, 11.4, 6.8, "Chi: cmc, mmol/L")
    says(c, 13.2, 0.2, "computed lines, rings are the readings")
