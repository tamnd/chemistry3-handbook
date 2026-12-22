"""F3, Chapter 5, fig:bud-one-line-two-sources. The same uncertainty from ten weighings and from a certificate."""

from random import Random

from _f3_04 import deviation, mean
from _f3_05 import READ, SPREAD

from chb.figlib import WIDE, figure

_r = Random(4)
_e = [_r.gauss(0, 1) for _ in range(10)]
TEN = [(v - mean(_e)) / deviation(_e) for v in _e]     # ten made-up readings, brought to the mean 0 and s = 1
assert abs(deviation(TEN) - 1) < 1e-12


@figure("f3-05-one-line-two-sources", size=(WIDE, 1.9), kind="drawing",
        alt="Two upright ranges of equal length. The left one stands beside ten dots and has the words ten weighings. The right one stands "
            "beside a sheet of paper and has the word certificate.")
def one_line_two_sources(c):
    for x, words in ((0, "ten weighings"), (13, "certificate")):
        c.segment((x, -1.5), (x, 1.5), color=SPREAD, width=2.0)
        for y in (-1.5, 1.5):
            c.segment((x - 0.4, y), (x + 0.4, y), color=SPREAD, width=2.0)
        c.point((x, 0), color=SPREAD, r=2.8)
        c.text((x - 1.7 if x == 0 else x + 1.8, -3.6), words)
    for i, v in enumerate(TEN):
        c.point((-5.2 + 0.42 * i, 1.5 * v), color=READ, r=2.0)
    c.polygon([(14.4, -2.1), (17.6, -2.1), (17.6, 2.1), (14.4, 2.1)], width=1.0, fill="white")
    for k in range(4):
        c.segment((14.8, 1.4 - 0.7 * k), (17.2 if k else 16.4, 1.4 - 0.7 * k), color="muted", width=0.8)
    c.text((16, -1.45), "± u", color=SPREAD)
    for y in (-1.5, 1.5):
        c.segment((0.7, y), (12.3, y), color="muted", width=0.6, dash="dashed")
    c.text((6.5, 0), "one line in the budget")


