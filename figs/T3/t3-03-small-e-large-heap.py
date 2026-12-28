"""T3, Chapter 3, fig:cta-small-e. E against the tonnes of a year, with lines of equal waste."""

from _t3 import GONE, page, says, tint, words
from _t3_03 import LADDER, Paper, dot

from chb.figlib import figure

NAMES = {"medicines": (11, 170), "fine chemicals": (1500, 85), "bulk chemicals": (2e4, 8.5), "oil refining": (9e5, 0.17)}     # where the name begins


@figure("t3-03-small-e-large-heap", size=(5.3, 3.6), kind="graph",
        alt="A map on two log scales: tonnes of product a year from 10 to 100 million, E from 0.01 to 1000. Four boxes run from the upper left, medicines, to the lower right, oil refining. Dashed lines join points with the same waste a year: 1000 tonnes, 100 000 and 10 million. The refinery of the example, 10 million tonnes and 0.1, stands near a million tonnes of waste; the medicine, 100 tonnes and 60, at 6000.")
def small(c):
    page(c, 5.3, 3.6)
    f = Paper(c, (1.6, 12.4), (1.75, 8.1), (10, 1e8), (0.01, 1000), True, True)
    f.bottom([10, 1e3, 1e5, 1e7], "tonnes of product in a year", ["10", "1000", "100 000", "10 million"], grid=True)
    f.left([0.01, 0.1, 1, 10, 100, 1000], "E", ["0.01", "0.1", "1", "10", "100", "1000"], grid=True)
    for name, ((t0, t1), (lo, hi)) in LADDER.items():
        a, b = f.at(t0, lo or 0.03), f.at(t1, hi)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GONE, 0.75), color=GONE, width=0.8)
        t, e = NAMES[name]
        words(c, *f.at(t, e), name, pos="right")
    for w, text in ((1e3, "1000 t"), (1e5, "100 000 t"), (1e7, "10 million t")):
        t0, t1 = max(10, w / 1000), min(1e8, w / 0.01)
        p, q = f.at(t0, w / t0), f.at(t1, w / t1)
        c.segment(p, q, width=1.0, dash="dashed")
        if w > 1e6:
            words(c, p[0] + 0.1, p[1] + 0.25, text, pos="right")
        else:
            r = f.at(w / 0.018, 0.018)
            words(c, r[0] - 0.05, r[1], text, pos="left")
    for t, e, mark in ((1e7, 0.1, "dot"), (100, 60, "square")):
        dot(c, f.at(t, e), mark, r=0.11)
    says(c, 13.2, 0.3, "computed from the table; dashed lines: waste in a year")
