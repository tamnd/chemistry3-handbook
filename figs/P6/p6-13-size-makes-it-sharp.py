"""P6, Chapter 13, fig:nei-size-sharp. The mean mark of small sheets and of the sheet without end."""

from _p6_13 import (
    ENERGY,
    FACTOR,
    FULL,
    MANY,
    SMALL,
    STORE,
    TOP,
    WAY,
    column,
    endless,
    graph,
    page,
    words,
)
from chb.figlib import figure


@figure("p6-13-size-makes-it-sharp", size=(FULL, 3.1), kind="graph",
        alt="Temperature from 1 to 4, mean mark from 0 to 1. The curves of 2, 3, 4, 6 and 8 squares on a side fall from 1, the "
            "larger the sheet, the steeper. The thick line without end falls to zero at 2.269 with an upright end.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.5, 1.3, 11.2, 7.0), (1, 4), (0, 1.05), [1, 1.5, 2, 2.5, 3, 3.5, 4], [0, 0.2, 0.4, 0.6, 0.8, 1.0],
              r"$kT/\varepsilon_\mathrm{n}$", "mean mark")
    for n, color, dash in ((2, STORE, "dashed"), (3, FACTOR, "solid"), (4, MANY, "solid"), (6, ENERGY, "dashed"), (8, WAY, "solid")):
        pts = [p for p in column(f"side_{n}") if 1 <= p[0] <= 4]
        c.path([g(*p) for p in pts], color=color, width=1.3, dash=dash)
        words(c, g(4.05, 0)[0], g(*pts[-1])[1], f"{n} on a side", pos="right", color=color, size=SMALL)
    pts = [1 + (TOP - 1) * (1 - (1 - i / 300) ** 4) for i in range(300)]
    c.path([g(t, endless(t)) for t in pts] + [g(TOP, 0), g(4, 0)], color="ink", width=2.6)
    words(c, *g(2.2, 0.12), "without end", pos="left")
    words(c, *g(2.32, 0.06), "2.269", pos="right", size=SMALL)
