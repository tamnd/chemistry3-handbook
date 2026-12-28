"""T3, Chapter 6, fig:nrj-error-electric-is-clean. Carbon dioxide of one kilowatt hour of heat against the grid."""

from _t3 import ENERGY, GREY, MARK, WATER, page, words
from _t3_06 import GAS, GRIDS, graph
from chb.figlib import FULL, figure


@figure("t3-06-error-electric-is-clean", size=(FULL, 3.0), kind="graph",
        alt="To the right the factor of the grid from 0 to 0.8, upwards kilograms for one kilowatt hour of heat. The gas boiler is "
            "a level line at 0.215. The heating wire is a line that rises with the grid, and crosses the boiler at 0.215. The heat "
            "pump rises a third as steeply and crosses at 0.645. Three marks on the lower axis are upstate New York, the United "
            "Kingdom and Puerto Rico.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.6, 1.9, 11.0, 6.6), (0, 0.8), (0, 0.8), [0, 0.2, 0.4, 0.6, 0.8], [0, 0.2, 0.4, 0.6, 0.8], "kg for 1 kWh on the grid", "kg for 1 kWh of heat", low=1.25)
    for k, ink, dash, t, up in ((0, GREY, "dashed", "gas boiler", -0.12), (1, ENERGY, "solid", "heating wire", 0), (1 / 3, WATER, "dotted", "heat pump", 0.12)):
        b = GAS if k == 0 else 0
        f.curve(((0, 0.8), (b, b + 0.8 * k)), color=ink, width=1.9, dash=dash)
        x, y = f(0.8, b + 0.8 * k)
        words(c, x + 0.15, y + up, t, pos="right", colour=ink)
    for (_, g), t, dx in zip(GRIDS, ("New York", "UK", "Puerto Rico"), (-0.45, 0.35, 0), strict=True):
        x, y = f(g, 0)
        f.curve(((g, g), (0, g)), color=GREY, width=0.8, dash="dotted")
        c.circle((x, y), 0.08, fill="ink", color="ink", layer=MARK)
        words(c, x + dx, y - 0.75, t, size="footnotesize")
