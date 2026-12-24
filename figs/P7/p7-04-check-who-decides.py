"""P7, Chapter 4, fig:lay-check-who-decides. Four borders with a hard layer and a cloud. Two sums are missing."""

from _p7 import STRUT, WATER, page, tint
from _p7_04 import row

from chb.figlib import FULL, figure

CASES = (("A", 20, 5, "4.0"), ("B", 20, 72, "?"), ("C", 5, 72, "?"), ("D", 40, 7.2, "6.1"))
assert all(s == "?" or round(row(a, b), 1) == float(s) for _, a, b, s in CASES)


@figure("p7-04-check-who-decides", size=(FULL, 2.4), kind="graph",
        alt="Four pairs of bars, in microfarads for each square centimetre. A: hard layer 20, cloud 5, both in a row 4.0. B: 20 and 72, both unknown. C: 5 and 72, "
            "both unknown. D: 40 and 7.2, both 6.1.")
def cases(c):
    page(c, FULL, 2.4)
    y = 1.6
    c.text((0.15, 1.25), STRUT + "in a row", pos="right", gap=0)
    for k, (name, a, b, s) in enumerate(CASES):
        x = 2.0 + 2.95 * k
        for d, v, ink in ((0, a, "#8A9099"), (0.95, b, WATER)):
            h = 3.1 * v / 72
            c.path([(x + d, y), (x + d + 0.75, y), (x + d + 0.75, y + h), (x + d, y + h)], closed=True, width=0.8, fill=tint(ink, 0.45 if d == 0 else 0.3))
            c.text((x + d + 0.375, y + h), STRUT + f"{v:g}", pos="above", gap=1)
        c.segment((x - 0.15, y), (x + 1.85, y), width=0.9)
        c.text((x + 0.85, 1.25), STRUT + s, color="accent")
        c.text((x + 0.85, 5.55), STRUT + r"\textbf{" + name + "}")
    c.path([(2.0, 0.3), (2.4, 0.3), (2.4, 0.6), (2.0, 0.6)], closed=True, width=0.8, fill=tint("#8A9099", 0.45))
    c.text((2.5, 0.45), STRUT + "hard layer", pos="right", gap=1)
    c.path([(5.2, 0.3), (5.6, 0.3), (5.6, 0.6), (5.2, 0.6)], closed=True, width=0.8, fill=tint(WATER, 0.3))
    c.text((5.7, 0.45), STRUT + "cloud, both in µF/cm²", pos="right", gap=1)
