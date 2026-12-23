"""A1, Chapter 4, fig:spc-one-crossing. The surplus of plus charge against the pH for 0.050 mol/L of citric acid with three amounts of sodium."""

import math

from _a1_04 import CITRIC, STRUT, page, solve, surplus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CT, TOP, LOW = 0.050, 0.20, -0.20
ROWS = [(na, solve([(CITRIC, CT, 0)], na), ink) for na, ink in ((0, "#7A9FEF"), (0.020, "#1D4ED8"), (0.100, "#12307A"))]
assert [round(p, 2) for _, p, _ in ROWS] == [2.24, 2.97, 5.58]


def reach(value, na):
    """The pH where the surplus has this value, by halving."""
    lo, hi = -2.0, 16.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if surplus(mid, [(CITRIC, CT, 0)], na) > value else (lo, mid)
    return lo


@figure("a1-04-only-one-crossing", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The surplus of plus charge from -0.2 to 0.2 mol/L against the pH from 0 to 14. Three curves fall from the upper left to the lower right. They cross the zero "
            "line once each, at pH 2.24 without sodium, 2.97 with 0.020 mol/L and 5.58 with 0.100 mol/L.")
def cross(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 14), (LOW, TOP), box=(1.35, 1.05, 13.1, 6.0))
    c.text((0.3, 6.5), STRUT + "surplus, mol/L", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=range(0, 15, 2), yticks=(-0.2, -0.1, 0, 0.1, 0.2), yticklabels=("$-0.2$", "$-0.1$", "0", "0.1", "0.2"), grid=True)
    c.segment(f(0, 0), f(14, 0), color="ink", width=1.4)
    for na, p, ink in ROWS:
        last = -99.0
        for k in range(1, 141):
            now = surplus(k / 10, [(CITRIC, CT, 0)], na)
            assert k == 1 or now < last
            last = now
        f.curve(lambda x, na=na: surplus(x, [(CITRIC, CT, 0)], na), max(0, reach(TOP, na)), min(14, reach(LOW, na)), color=ink, width=2.4, n=300)
        c.circle(f(p, 0), 0.13, n=24, fill="white", color=ink, width=1.6)
    for x, y, words, ink in ((7.4, -0.177, "no sodium: pH 2.24", "#4F74C4"), (7.4, -0.095, "0.020 mol/L: pH 2.97", "#1D4ED8"),
                             (6.0, 0.045, r"0.100 mol/L of $\mathrm{Na^+}$: pH 5.58", "#12307A")):
        c.text(f(x, y), STRUT + words, pos="right", color=ink)
    c.text(((f(0, 0)[0] + f(14, 0)[0]) / 2, 0.25), "pH", color="mutedtext")
    assert math.isclose(surplus(14, [(CITRIC, CT, 0)], 0), -1.15, abs_tol=1e-3)
