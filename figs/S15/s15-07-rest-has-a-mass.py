"""S15, Chapter 7, fig:run-rest-has-a-mass. 28.0 g of N2 and 3.00 g of H2 before, and ammonia with the rest of the nitrogen after."""

from _s15 import BUILDS, GREY, MARK, STRUT, page
from _s15_07 import MASS, bar, key, run

from chb.figlib import FULL, figure

START = {"N2": 28.0, "H2": 3.00}
FIRST, MADE, LEFT, _ = run({"N2": 1, "H2": 3}, {"NH3": 2}, {s: g / MASS[s] for s, g in START.items()})
REST, NEW = LEFT["N2"] * MASS["N2"], MADE["NH3"] * MASS["NH3"]
assert FIRST == "H2" and f"{REST:.1f} {NEW:.1f}" == "14.1 16.9" and abs(REST + NEW - 31.0) < 1e-9
X = lambda g: 2.0 + 0.355 * g      # cm on the page for grams


@figure("s15-07-rest-has-a-mass", size=(FULL, 1.6), kind="drawing",
        alt="Two bars of 31.0 g. Before: 28.0 g of N2 and 3.00 g of H2. After: 16.9 g of NH3, and 14.1 g of N2 that are left over, hatched.")
def f(c):
    page(c, FULL, 1.6)
    bar(c, X(0), 2.75, X(28), 3.65, BUILDS, k=0.75, sign=r"28.0 g N$_2$")
    bar(c, X(28), 2.75, X(31), 3.65, GREY, k=0.8)
    c.text((X(31) + 0.12, 3.2), r"3.00 g", pos="above right", gap=0)
    c.text((X(31) + 0.12, 3.15), r"H$_2$", pos="below right", gap=0)
    bar(c, X(0), 1.35, X(NEW), 2.25, MARK, k=0.65, sign=r"16.9 g NH$_3$")
    bar(c, X(NEW), 1.35, X(31), 2.25, BUILDS, dash=True)
    c.text((1.8, 3.2), STRUT + "before", pos="left")
    c.text((1.8, 1.8), STRUT + "after", pos="left")
    key(c, X(NEW), 0.65, r"14.1 g of N$_2$, left over", BUILDS)
