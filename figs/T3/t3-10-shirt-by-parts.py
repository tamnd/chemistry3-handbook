"""T3, Chapter 10, fig:lca-by-parts. The account of the shirt on two grids."""

from _t3 import ENERGY, GREY, MASS, WATER, page, says, words
from _t3_10 import GRID, bar, shirt

from chb.figlib import figure


@figure("t3-10-shirt-by-parts", size=(5.3, 3.1), kind="graph", aspect="auto",
        alt="Two stacked bars for one shirt with fifty washes and fifty turns in the dryer. United Kingdom: cloth 3.35, washes 0.16, dryer 0.66, together 4.26 kilograms. Puerto Rico: cloth 3.35, washes 0.63, dryer 2.63, together 6.70. The way and the end are too thin to read, together 0.09.")
def fig(c):
    page(c, 5.3, 3.1)
    k, x0 = 1.62, 0.5
    for y, place in ((5.0, "United Kingdom"), (2.4, "Puerto Rico")):
        parts = shirt(GRID[place])
        words(c, x0, y + 1.55, f"electricity as in {'the United Kingdom, 2025' if place[0] == 'U' else 'Puerto Rico, 2023'}: {GRID[place]:.3f} kg for 1 kWh", pos="right")
        x = x0
        for v, ink, hatch, t in zip((parts[0], parts[1], parts[2], parts[3] + parts[4]), (MASS, WATER, ENERGY, GREY), (False, True, False, False), ("cloth", "wash", "dryer", "")):
            bar(c, x, y, v * k, 0.8, ink, hatch=hatch)
            if t:
                words(c, x + v * k / 2, y + (1.07 if t == "wash" and v < 0.5 else 0.4 if t != "wash" else 1.07), f"{t} {v:.2f}" if v > 0.7 or t == "wash" else f"{v:.2f}")
            x += v * k
        words(c, x + 0.12, y + 0.4, f"{sum(parts):.2f} kg", pos="right")
    words(c, x0, 1.6, "The thin grey end is the lorry and the landfill together, 0.09 kg.", pos="right", colour="mutedtext")
    says(c, 13.2, 0.45, "computed with factors, 50 washes and 50 turns")
