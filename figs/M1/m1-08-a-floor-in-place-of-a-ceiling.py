"""M1, Chapter 8, fig:cei-floor. Delta G against temperature: styrene with a ceiling, sulfur with a floor."""

from _m1_08 import BACK, COLD, FULL, HOT, STYRENE, W, dot, figure, graph, page, tint, words

SULFUR = (16.0, 37.0)
assert round(1000 * SULFUR[0] / SULFUR[1]) == 432
SETS = (("styrene: a ceiling", STYRENE, (0, 600), (-50, 30), [0, 200, 400, 600], [-40, -20, 0, 20], COLD, "400 °C"),
        ("sulfur: a floor", SULFUR, (0, 300), (-5, 7), [0, 100, 200, 300], [-4, -2, 0, 2, 4, 6], HOT, "159 °C"))


@figure("m1-08-a-floor-in-place-of-a-ceiling", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of the change of the Gibbs energy against temperature. Left, styrene: the line climbs from minus 42 and crosses zero at 400 degrees Celsius. Right, sulfur: the line falls from about 6 and crosses zero at 159 degrees. The area below zero is marked: chains grow there.")
def f(c):
    page(c, FULL, 2.6)
    for x0, (name, (h, s), xr, yr, xt, yt, colour, text) in zip((1.2, 7.95), SETS, strict=True):
        box = (x0, 1.15, x0 + 5.2, 5.5)
        lo, hi = (x0, 1.15), (x0 + 5.2, 1.15 + 4.35 * (0 - yr[0]) / (yr[1] - yr[0]))
        c.polygon([lo, (hi[0], lo[1]), hi, (lo[0], hi[1])], fill=tint(colour, 0.9), color=None, layer=BACK)
        g = graph(c, xr, yr, box, xt, yt, "temperature, °C", grid=False)
        words(c, x0 + 2.7, 6.2, name)
        words(c, x0 - 0.1, 5.8, r"$\Delta G$, kJ/mol", pos="right")
        c.segment(g(xr[0], 0), g(xr[1], 0), color="ink", width=0.8)
        c.path([g(t, h - (t + 273.15) * s / 1000) for t in xr], color=colour, width=1.9)
        zero = 1000 * h / s - 273.15
        dot(c, g(zero, 0), "full", colour)
        words(c, *(g(zero, 0) + ((-0.15, 0.32) if h < 0 else (0.15, 0.32))), text, pos="left" if h < 0 else "right")
        words(c, *(g(xr[1] * (0.68 if h < 0 else 0.3), yr[0] * 0.72)), "chains grow", colour)
