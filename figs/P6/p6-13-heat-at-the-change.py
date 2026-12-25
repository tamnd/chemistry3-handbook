"""P6, Chapter 13, fig:nei-heat. The heat capacity of sheets of four sizes."""

from _p6_13 import ENERGY, FACTOR, FULL, MANY, SMALL, WAY, column, graph, page, words
from chb.figlib import figure


@figure("p6-13-heat-at-the-change", size=(FULL, 2.9), kind="graph",
        alt="Temperature from 1.5 to 3.5, heat capacity for each square from 0 to 2 k. Four hills near 2.3. The highest points are "
            "0.82, 1.19, 1.55 and 1.90 for 4, 8, 16 and 32 on a side, and the hills get narrower.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.3, 12.8, 6.4), (1.5, 3.5), (0, 2.05), [1.5, 2, 2.5, 3, 3.5], [0, 0.5, 1.0, 1.5, 2.0], r"$kT/\varepsilon_\mathrm{n}$",
              "heat capacity for each square, in $k$")
    tops = []
    for n, color, dash in ((4, MANY, "solid"), (8, FACTOR, "dashed"), (16, ENERGY, "solid"), (32, WAY, "solid")):
        pts = [p for p in column(f"side_{n}", "heat-by-size.csv") if 1.5 <= p[0] <= 3.5]
        c.path([g(*p) for p in pts], color=color, width=1.4, dash=dash)
        _t, h = max(pts, key=lambda p: p[1])
        tops.append(f"{h:.2f}")
        words(c, *g({4: 2.72, 8: 2.52, 16: 2.42, 32: 2.36}[n], {4: 0.86, 8: 1.13, 16: 1.5, 32: 1.88}[n]), f"{n} on a side: {h:.2f}", pos="right", color=color, size=SMALL)
    assert tops == ["0.82", "1.19", "1.55", "1.90"]
