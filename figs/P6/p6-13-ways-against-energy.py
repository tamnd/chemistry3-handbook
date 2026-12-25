"""P6, Chapter 13, fig:nei-ways-energy. The full count of the grid of 16 squares."""

from _p6_13 import (
    BACK,
    FULL,
    MANY,
    MARK,
    SIXTEEN,
    SMALL,
    decades,
    graph,
    log10,
    page,
    tint,
    words,
)
from chb.figlib import figure


@figure("p6-13-ways-against-energy", size=(FULL, 2.8), kind="graph",
        alt="Energy of the grid from -32 to 32, number of ways in powers of ten. The dots rise from 2 at -32 and 32 at -24 to "
            "20,524 at 0, and they fall in the same way to 2 at +32.")
def f(c):
    page(c, FULL, 2.8)
    at, names = decades(0, 5)
    g = graph(c, (1.9, 1.3, 12.9, 6.3), (-35, 35), (0, 5), [-32, -24, -16, -8, 0, 8, 16, 24, 32], at,
              r"energy of the grid in $\varepsilon_\mathrm{n}$", "number of ways", yticklabels=names)
    for e, n in SIXTEEN.items():
        c.segment(g(e, 0), g(e, log10(n)), color=tint(MANY, 0.45), width=3.0, layer=BACK)
        c.circle(g(e, log10(n)), 0.1, color=MANY, fill=MANY, width=0.4, layer=MARK)
    words(c, *g(0, 4.68), "20,524", size=SMALL)
    words(c, *g(-24, 1.88), "32", size=SMALL)
    words(c, *g(-32, 0.68), "2", size=SMALL)
    assert SIXTEEN[32] == SIXTEEN[-32] == 2
