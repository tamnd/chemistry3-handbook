"""B3, Chapter 10, fig:swi-two-sugars. Growth on two sugars, computed: a doubling in 40 minutes for 160 minutes, a pause of 40 minutes, then a doubling in 60 minutes."""

from _b3 import page
from _b3 import note
from _b3_01 import plot, words
from _b3_10 import grape, milk
from chb.figlib import FULL, figure


def doublings(t):
    return t / 40 if t <= 160 else 4 if t <= 200 else 4 + (t - 200) / 60


@figure("b3-10-two-sugars-one-curve", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The number of cells against time. The curve rises steeply for 160 minutes on grape sugar, is flat for 40 minutes, and then rises less steeply on milk sugar.")
def two_sugars(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.3, 1.25, 11.6, 4.8, (0, 380), (0, 7.4), list(range(0, 361, 60)), [0, 2, 4, 6], "minutes", "how many times as many cells", True, None, ["1", "4", "16", "64"])
    a, b = at(160, 0), at(200, 7.4)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill="#FEF3C7", color=None)
    c.path([at(t, doublings(t)) for t in (0, 160, 200, 380)], color="#0F6868", width=2.0)
    p, q, r = at(62, 3.6), at(180, 6.8), at(300, 3.8)
    words(c, p[0], p[1], "grape sugar")
    grape(c, p[0], p[1] + 0.55, 0.22)
    words(c, q[0], q[1], "pause")
    words(c, r[0], r[1], "milk sugar")
    milk(c, r[0], r[1] - 0.55, 0.2)
    note(c, 5.0, 0.35, "computed with chosen numbers")
