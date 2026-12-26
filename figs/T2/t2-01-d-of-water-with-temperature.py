"""T2, Chapter 1, fig:stw-d-of-water. The measured diffusion coefficient of water in water from 0 to 50 °C, from the table data/F1/water-diffusion."""

from _t2 import WATER, says, tint, words
from _t2_01 import MARK, graph, page, water_table

from chb.figlib import FULL, figure

TABLE = water_table()
assert TABLE[0] == (0, 1.129) or round(TABLE[0][1], 2) == 1.13
assert round(TABLE[-1][1], 2) == 3.97 and round(TABLE[-1][1] / TABLE[0][1], 1) == 3.5


@figure("t2-01-d-of-water-with-temperature", size=(FULL, 2.75), kind="graph",
        alt="Seven filled points that climb with the temperature, from 1.13 at 0 degrees to 3.97 at 50 degrees, in units of ten to "
            "the minus nine square metres per second. The climb gets steeper.")
def views(c):
    page(c, FULL, 2.75)
    g = graph(c, (1.4, 1.5, 9.4, 5.9), (0, 52), (0, 4.3), [0, 10, 20, 30, 40, 50], [0, 1, 2, 3, 4], "temperature in °C",
            "diffusion coefficient in $10^{-9}$ m²/s")
    c.path([g(*p) for p in TABLE], color=tint(WATER, 0.4), width=1.2)
    for t, d in TABLE:
        c.circle(g(t, d), 0.1, fill=WATER, color=WATER, width=0.5, layer=MARK)
        if t in (0, 25, 50):
            words(c, g(t, d)[0] + 0.15, g(t, d)[1] - 0.3, f"{d:.2f}", pos="right", colour=WATER)
    words(c, 10.0, 4.6, ["0 to 50 °C:", "3.5 times as fast"], pos="right")
    words(c, 10.0, 2.9, ["on the kelvin scale:", "18 \\% warmer"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "measured")
