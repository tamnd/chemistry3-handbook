"""T3, Chapter 5, fig:cbr-year-of-metal. Six metals: what one product needs, beside what the mines give."""

from _t3 import GONE, GREY, MASS, STRUT, page, says
from _t3_05 import METALS, NEED, Paper, beside, dot

from chb.figlib import figure


@figure("t3-05-a-year-of-metal", size=(5.3, 3.4), kind="graph", aspect="auto",
     alt="Six rows on a scale with steps of ten in tonnes. Each has a ring for the need, between 37 and 130 t, and a square for the mines in 2025. For palladium 71 beside 190 and for platinum 130 beside 170 the marks nearly touch. For cobalt, nickel, copper and iron the mines lie four to seven steps further right.")
def year(c):
    page(c, 5.3, 3.4)
    p = Paper(c, (2.5, 12.6), (1.5, 6.9), (10, 1e10), (6, 0), True)
    p.bottom([10.0 ** k for k in range(1, 11)], "tonnes in a year", ["10", "100", "1000", "$10^4$", "$10^5$", "$10^6$", "$10^7$", "$10^8$", "$10^9$", "$10^{10}$"], grid=True)
    for i, (n, (_, mined)) in enumerate(METALS.items()):
        a, b = p.at(NEED[n], i + 0.5), p.at(mined, i + 0.5)
        c.segment(a, b, color=GREY, width=0.9)
        dot(c, a, "ring", GONE, 0.12)
        dot(c, b, "square", MASS, 0.11)
        c.text((2.3, a[1]), STRUT + n, pos="left", gap=0)
        if i < 2:
            beside(c, b, f"{NEED[n]:.0f} of {mined}", "right", 0.25)
    dot(c, (3.0, 7.9), "ring", GONE, 0.12)
    beside(c, (3.0, 7.9), "needed", "right", 0.25)
    dot(c, (5.4, 7.9), "square", MASS, 0.11)
    beside(c, (5.4, 7.9), "from the mines", "right", 0.25)
    says(c, 13.2, 7.9, "computed needs, mines of 2025")
