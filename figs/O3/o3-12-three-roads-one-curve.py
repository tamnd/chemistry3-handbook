"""O3, Chapter 12: three roads one curve."""

from _o3_12 import KW, roads, total
from _o3_12_draw import FULL, page, axes, BASE, curve, FREE, lines, math, model, np, WATER, words, figure


@figure("o3-12-three-roads-one-curve", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Logarithm of the rate constant against pH from 0 to 14. A blue line falls with slope minus one, a green line is "
            "flat at minus six, and a purple line rises with slope one. The thick black curve follows the highest line: down "
            "to pH 4, flat to pH 8, then up.")
def three_roads_one_curve(c):
    page(c, FULL, 2.85)
    k = (1e-6, 1e-2, 1.0)
    at = axes(c, (1.6, 9.6, 1.1, 6.5), (0, 14), (-9, 0), [0, 2, 4, 6, 8, 10, 12, 14], [-8, -6, -4, -2, 0], "pH", "$\\lg\\,(k_\\mathrm{obs}\\ \\mathrm{in\\ 1/s})$")
    x = np.linspace(0, 14, 281)
    for r, ink, dash in zip(roads(x, k, KW), (WATER, FREE, BASE), ("dashed", "solid", "dash dot")):
        curve(c, at, x, np.log10(r), (-9, 0), ink, 1.1, dash)
    curve(c, at, x, np.log10(total(x, k, KW)), (-9, 0), "ink", 2.2)
    words(c, at(1.2, 0)[0], at(0, -2.45)[1], "acid, slope −1", FREE, pos="right")
    words(c, *at(6, -5.5), "water, flat", WATER)
    words(c, *at(10.0, -3.2), "base, slope +1", BASE, pos="left")
    lines(c, 10.1, 5.4, ["The thick curve is", "the sum. It hugs the", "highest line."], pos="right")
    lines(c, 10.1, 2.9, ["At pH 4 and pH 8", "two roads are equal.", "There the curve lies", "0.3 above them."], "mutedtext", pos="right")
    for p in (4, 8):
        c.circle(at(p, math.log10(2e-6)), 0.09, fill="white", color="ink", width=1.0, layer=6)
    model(c, 13.4, 6.75)
