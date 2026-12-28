"""T3, Chapter 11, fig:fpr-wrong-cotton. The month against the trips of each bag, both axes in steps of ten."""

import math

from _t3 import GREY, MASS, page, says, words
from _t3_11 import BAG, PAPER, THIN, TIES

from chb.figlib import figure

X0, Y0, X1, Y1 = 1.6, 1.9, 11.4, 7.3
TOP, LOW = math.log10(400), math.log10(0.5)


def at(n, v):
    return X0 + (X1 - X0) * math.log10(n) / 3, Y0 + (Y1 - Y0) * (math.log10(v) - LOW) / (TOP - LOW)


@figure("t3-11-error-cotton-is-better", size=(5.3, 3.3), kind="graph", aspect="auto",
        alt="Straight falling lines on axes in steps of ten. To the right the trips of each bag from 1 to 1000, upwards the kilograms of carbon dioxide equivalent of one month from 1 to 300. A dotted level line at 2.08: thin bags for one trip. The line for paper meets it after 3 trips, the one for woven plastic after 11, the one for cotton after 131.")
def fig(c):
    page(c, 5.3, 3.3)
    for n in (1, 10, 100, 1000):
        c.segment(at(n, 0.5), at(n, 400), color=GREY, width=0.4)
        words(c, at(n, 1)[0], Y0 - 0.35, str(n))
    for v in (1, 10, 100):
        c.segment(at(1, v), at(1000, v), color=GREY, width=0.4)
        words(c, X0 - 0.15, at(1, v)[1], str(v), pos="left")
    c.segment((X0, Y0), (X1 + 0.3, Y0), width=1.0)
    c.segment((X0, Y0), (X0, Y1 + 0.2), width=1.0)
    words(c, X0 - 0.2, Y1 + 0.6, "kg CO$_2$e for the month", pos="right")
    words(c, (X0 + X1) / 2, Y0 - 0.95, "trips of each bag")
    c.segment(at(1, THIN), at(1000, THIN), width=1.5, dash="dotted")
    words(c, at(50, THIN)[0], at(1, THIN)[1] - 0.3, "thin bags, one trip")
    for name, label, dx in (("paper", "paper", 0), ("woven plastic", "woven plastic", 0), ("cotton", "cotton", 0)):
        i = BAG[name][2]
        end = min(1000, i / 0.5)
        ink, dash = (MASS, "dashed") if name == "woven plastic" else (PAPER, "solid")
        c.segment(at(1, i), at(end, i / end), color=ink, width=1.9, dash=dash)
        n = i / THIN
        x, y = at(n, THIN)
        c.circle((x, y), 0.08, color="ink", fill="ink")
        words(c, x + 0.12, y + 0.32, str(math.ceil(n)), pos="right")
        x, y = at(1.35, i / 1.35)
        words(c, x + 0.12, y + 0.25, label, pos="right", colour=ink)
    assert math.ceil(TIES["no second life"]) == 131
    says(c, 13.2, 0.35, "computed from the report of 2011")
