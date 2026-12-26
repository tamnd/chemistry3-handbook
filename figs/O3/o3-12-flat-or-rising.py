"""O3, Chapter 12: flat or rising."""

from _o3_12_draw import FULL, page, axes, computed, LINES, lines, model, MODELS, tag, figure


@figure("o3-12-flat-or-rising", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Rate constant against the concentration of the acid HA, for two reactions in four flasks. The points of A lie on "
            "a flat line. The points of B lie on a rising line that starts above zero.")
def flat_or_rising(c):
    page(c, FULL, 2.65)
    at = axes(c, (1.6, 9.4, 1.1, 5.9), (0, 0.1), (0, 3), [0, 0.02, 0.04, 0.06, 0.08, 0.1], [0, 1, 2, 3], "[HA], mol/L", "$k_\\mathrm{obs},\\ 10^{-3}\\ \\mathrm{1/s}$")
    for name, start, slope in (("A", 1.6, 0.0), ("B", 0.8, 20.0)):
        c.path([at(0, start), at(0.1, start + 0.1 * slope)], color=MODELS[name], width=1.6, dash=LINES[name])
        c.circle(at(0, start), 0.1, fill="white", color=MODELS[name], width=1.2, layer=5)
        for q in (0.02, 0.04, 0.06, 0.08):
            computed(c, *at(q, start + slope * q), MODELS[name], 0.09)
        tag(c, name, at(0.1, 0)[0] + 0.35, at(0, start + 0.1 * slope)[1])
    lines(c, 10.3, 5.15, ["rising: general", "slope = $k_\\mathrm{HA}$"], MODELS["B"], pos="right")
    lines(c, 10.3, 3.65, ["flat: specific", "slope = 0"], MODELS["A"], pos="right")
    lines(c, 10.3, 1.75, ["At the left end", "there is no buffer."], "mutedtext", pos="right")
    model(c, 13.4, 6.35)
