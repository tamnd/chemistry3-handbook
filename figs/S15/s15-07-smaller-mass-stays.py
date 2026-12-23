"""S15, Chapter 7, fig:run-smaller-mass-stays. 4.00 g of H2 and 16.0 g of O2, and what they become, in grams."""

from _s15 import BUILDS, GREY, STRUT, WATER, page
from _s15_07 import MASS, bar, key, run

from chb.figlib import FULL, figure

START = {"H2": 4.00, "O2": 16.0}
_, MADE, LEFT, _ = run({"H2": 2, "O2": 1}, {"H2O": 2}, {s: g / MASS[s] for s, g in START.items()})
REST, WET = LEFT["H2"] * MASS["H2"], MADE["H2O"] * MASS["H2O"]
assert f"{REST:.2f} {WET:.1f}" == "1.98 18.0" and abs(REST + WET - 20.0) < 1e-9
X = lambda g: 2.2 + 0.53 * g      # cm on the page for grams


@figure("s15-07-smaller-mass-stays", size=(FULL, 1.6), kind="drawing",
        alt="Two bars of 20.0 g. Before: 4.00 g of H2 and 16.0 g of O2. After: 1.98 g of H2 that are left over, hatched with a dashed edge, and 18.0 g of water.")
def f(c):
    page(c, FULL, 1.6)
    bar(c, X(0), 2.75, X(4), 3.65, BUILDS, k=0.7, sign=r"4.00 g H$_2$")
    bar(c, X(4), 2.75, X(20), 3.65, GREY, k=0.75, sign=r"16.0 g O$_2$")
    bar(c, X(0), 1.35, X(REST), 2.25, BUILDS, dash=True)
    bar(c, X(REST), 1.35, X(20), 2.25, WATER, k=0.7, sign=r"18.0 g H$_2$O")
    c.text((2.0, 3.2), STRUT + "before", pos="left")
    c.text((2.0, 1.8), STRUT + "after", pos="left")
    key(c, X(0), 0.65, r"1.98 g of H$_2$, left over", BUILDS)
