"""A3, Chapter 1, fig:ins-check-blank. Three cups that call themselves the blank of a colour test on orange juice."""

from _a3 import STRUT, page
from _a3_01 import cell
from chb.figlib import FULL, figure

COLOURS = "real"
CUPS = (("A", "#EAF4FC", ("water with", "a drop of the reagent")), ("B", "#FFE08A", ("clear, filtered juice,", "no reagent")),
        ("C", "#F6A12C", ("cloudy juice,", "no reagent")))


@figure("a3-01-check-the-best-blank", size=(FULL, 2.0), kind="drawing",
        alt="Three cups. A: water with a drop of the reagent. B: clear, filtered juice without the reagent. C: cloudy juice with bits in it, without the reagent.")
def cups(c):
    page(c, FULL, 2.0)
    for k, (name, ink, words) in enumerate(CUPS):
        m = 2.3 + 4.43 * k
        cell(c, m - 0.75, 1.5, 1.5, 2.6, fill=ink)
        if k == 2:
            for p in ((-0.5, 0.4), (-0.1, 0.8), (0.4, 0.5), (0.2, 1.3), (-0.4, 1.5), (0.5, 1.7), (-0.05, 1.8), (0.1, 0.25), (-0.55, 1.0), (0.45, 1.1)):
                c.segment((m + p[0] - 0.07, 1.5 + p[1]), (m + p[0] + 0.07, 1.5 + p[1] + 0.05), color="#9A5B0A", width=1.6)
        c.text((m, 4.6), STRUT + name)
        for j, t in enumerate(words):
            c.text((m, 0.95 - 0.5 * j), STRUT + t)
