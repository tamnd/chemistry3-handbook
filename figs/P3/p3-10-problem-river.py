"""P3, Chapter 10, fig:mix-problem-river. Three samples of river water and the line of water that is full of oxygen."""

from _p3 import page
from _p3_10 import FIRST, WATER, oxygen, pl

from chb.figlib import FULL, figure

W, H = 0.9 * FULL, 2.5


@figure("p3-10-problem-river", size=(W, H), kind="graph",
        alt="Milligrams of oxygen in a litre against the temperature from 0 to 35 degrees Celsius, with the falling curve of water "
            "in balance with air. Sample A at 10 degrees has 9.0 and lies below the curve. Sample B at 25 degrees has 8.3 and lies "
            "on it. Sample C at 25 degrees has 10.5 and lies above it.")
def river(c):
    page(c, W, H)
    f = pl.Frame(c, (0, 35), (6, 15), box=(1.2, 0.9, 9.6, 5.6))
    f.axes(r"\theta", "", "°C", "", xticks=range(0, 36, 5), yticks=(6, 8, 10, 12, 14))
    c.text((1.4, 6.05), "oxygen, mg/L", pos="right")
    f.curve(oxygen, color=WATER)
    c.text(f(6, oxygen(6)) + (0.15, 0.05), "in balance with air", pos="above right", color=WATER)
    for name, t, y in (("A", 10, 9.0), ("B", 25, 8.26), ("C", 25, 10.5)):
        c.points([f(t, y)], r=2.8, color=FIRST)
        c.text(f(t, y) + (0.08, 0.08), name, pos="above right", color=FIRST)
