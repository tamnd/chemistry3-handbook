"""S15, Chapter 2, fig:doz-summary-mole. The number, the name and the sum on one page."""

from _s15 import COUNTS, MARK, box, page
from _s15_02 import N_A, sci

from chb.figlib import FULL, figure


@figure("s15-02-summary-mole", size=(FULL, 2.6), kind="map",
        alt="A map with four boxes. At the top: one mole is 6.02 times ten to the 23 of a thing. At the left, how many moles, n. At the right, how many things, N. An arrow to the right says times the number, "
            "an arrow to the left divided by the number. At the bottom: always say of what, 1 mol of O2 molecules has 2 mol of O atoms.")
def keep(c):
    page(c, FULL, 2.6)
    box(c, 6.7, 5.7, 7.6, 1.2, ["one mole of a thing", "is 6.02 × 10²³ of it"], colour=MARK, strong=True)
    a = box(c, 2.1, 3.1, 3.9, 1.5, ["how many moles, n", "in mol"])
    b = box(c, 11.3, 3.1, 3.9, 1.5, ["how many things, N", "a number"])
    for s, (p, q) in ((1, (a, b)), (-1, (b, a))):
        x0, x1 = p[0] + s * 2.05, q[0] - s * 2.05
        c.arrow((x0, 3.1 + 0.25 * s), (x1, 3.1 + 0.25 * s), color=COUNTS, width=1.1)
    c.label((6.7, 3.45), r"\times\ " + sci(N_A), pos="above", gap=0.08, color=COUNTS)
    c.label((6.7, 2.75), r"\text{divided by}\ " + sci(N_A), pos="below", gap=0.08, color=COUNTS)
    box(c, 6.7, 0.75, 11.6, 1.2, ["Of what? Always name the thing.", "1 mol of O₂ molecules has 2 mol of O atoms."], colour=MARK)
