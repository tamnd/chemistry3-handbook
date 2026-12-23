"""F3, Chapter 11, fig:man-honest-bar. The mean of L118 with two bars: from its own three results, and with the scatter of the trial."""

import math

from _f3_11 import E_IN, E_OUT, IN, IODINE, KNOWN, NIST, NIST_U95, OUT, mean, stdev, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MEAN, OWN, HONEST = mean(IODINE["L118"]), stdev(IODINE["L118"]) / math.sqrt(3), math.sqrt(E_OUT ** 2 + E_IN ** 2 / 3)
assert f"{MEAN:.0f} {OWN:.1f} {HONEST:.1f}" == "141 0.6 13.5"


@figure("f3-11-honest-bar", size=(FULL, 1.6), aspect="auto", kind="graph",
        alt="One mean, 141 milligrams per kilogram, drawn two times. With the bar of its own three results, 0.6, it is far from the certified value of 130.9. With the bar of the trial, "
            "13.5, the certified value lies inside the bar.")
def honest_bar(c):
    f = ph.Frame(c, (99, 157), (-1.15, 3.7))
    c.path([f(122, 0), f(157, 0)], width=0.8)
    for v in range(125, 156, 5):
        c.tick(f(v, 0))
        c.text(f(v, 0), str(v), pos="below", gap=3)
    c.polygon([f(NIST - NIST_U95 / 2, 0), f(NIST + NIST_U95 / 2, 0), f(NIST + NIST_U95 / 2, 2.9), f(NIST - NIST_U95 / 2, 2.9)], fill=tint(KNOWN, 0.8), color="none", width=0)
    c.path([f(NIST, 0), f(NIST, 2.9)], color=KNOWN, width=1.1)
    c.text(f(NIST, 3.35), "certified value", pos="center", color=KNOWN)
    for y, u, colour, words in ((2.2, OWN, OUT, "with its own three results: 0.6"), (0.95, HONEST, IN, "with the trial: 13.5")):
        c.text(f(99.2, y), words, pos="right", gap=0, color=colour)
        c.path([f(MEAN - u, y), f(MEAN + u, y)], color=colour, width=1.6)
        for v in (MEAN - u, MEAN + u):
            c.path([f(v, y - 0.22), f(v, y + 0.22)], color=colour, width=1.2)
        c.point(f(MEAN, y), color=colour, r=2.2)
    c.text(f(MEAN, 3.35), "L118", pos="center")
    c.text(f(139.5, -1.05), "iodine, mg in 1 kg", pos="center")
