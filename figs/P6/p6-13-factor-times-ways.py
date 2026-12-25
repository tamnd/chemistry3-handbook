"""P6, Chapter 13, fig:nei-product. The share of each energy of the grid of 16 squares at three temperatures."""

from _p6_13 import FACTOR, FULL, MANY, graph, page, rect, shares, words
from chb.figlib import figure


@figure("p6-13-factor-times-ways", size=(FULL, 2.6), kind="graph",
        alt="Three graphs of the share against the energy from -32 to 32. At kT = 1.8 one column at -32 has 78 percent. At 2.5 the "
            "columns go from 34 percent at -32 down to nearly nothing at 0. At 6 the columns form a hill between -20 and 10.")
def f(c):
    page(c, FULL, 2.6)
    for i, t in enumerate((1.8, 2.5, 6.0)):
        x = 1.35 + 4.15 * i
        g = graph(c, (x, 1.25, x + 3.55, 5.2), (-35, 35), (0, 0.85), [-32, 0, 32], [0, 0.2, 0.4, 0.6, 0.8] if i == 0 else [],
                  "", "share" if i == 0 else "", over=0.1)
        for e, p in shares(t).items():
            if p > 0.0005:
                u, v = g(e, 0), g(e, p)
                rect(c, u[0] - 0.075, u[1], u[0] + 0.075, v[1], color=MANY, fill=MANY, k=0.35, width=0.5)
        words(c, x + 2.0, 4.6, rf"$kT = {t}\,\varepsilon_\mathrm{{n}}$", color=FACTOR)
    words(c, 7.3, 0.4, r"energy of the grid in $\varepsilon_\mathrm{n}$")
    assert round(100 * shares(1.8)[-32]) == 78
