"""O3, Chapter 12: slowest ph of glucose."""

from _o3_12 import hudson, lowest, roads, total
from _o3_12_draw import FULL, page, axes, BASE, curve, FREE, lines, math, measured, np, tint, WATER, words, figure


@figure("o3-12-slowest-ph-of-glucose", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Logarithm of Hudson's rate constant of glucose against pH. Thirteen measured points: a flat floor from about pH "
            "3 to pH 7, a rise on the left in acid and a steep rise on the right in base. A band from pH 3.4 to pH 5.9 marks "
            "the slowest region, and its middle is at 4.6.")
def slowest_ph_of_glucose(c):
    page(c, FULL, 2.95)
    at = axes(c, (1.6, 10.0, 1.1, 6.6), (0, 11), (-2.4, 0.6), [0, 2, 4, 6, 8, 10], [-2, -1, 0], "pH", "$\\lg\\,(k\\ \\mathrm{in\\ 1/min})$")
    low, k = lowest()
    a, b = at(3.4, -2.4), at(5.9, 0.6)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(WATER, 0.86), color=None, layer=0)
    x = np.linspace(0, 11, 331)
    for r, ink, dash in zip(roads(x), (WATER, FREE, BASE), ("dashed", "solid", "dash dot")):
        curve(c, at, x, np.log10(r), (-2.4, 0.6), ink, 0.9, dash)
    curve(c, at, x, np.log10(total(x)), (-2.4, 0.6), "ink", 1.7)
    for ph, v, how in hudson():
        measured(c, *at(ph, math.log10(v)), colour=FREE if how == "H" else BASE)
    c.arrow(at(low, -1.35), at(low, -1.93), color="ink", width=0.9)
    words(c, *at(low, -1.17), "slowest: 4.6")
    lines(c, *at(low, 0.2), ["within", "1 percent"], WATER)
    lines(c, 10.3, 5.9, ["points: measured,", "in weak acid (blue)", "and weak base (purple)"], pos="right")
    lines(c, 10.3, 3.75, ["curve: the sum of", "three roads"], pos="right")
    lines(c, 10.3, 2.2, ["In the band itself", "nobody measured here.", "The curve fills it in."], "mutedtext", pos="right")
