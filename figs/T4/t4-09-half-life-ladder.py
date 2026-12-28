"""T4, Chapter 9, fig:crk-half-life-ladder. The half-life of ethane in the model against the temperature, with a scale of powers of ten."""

from _t4_09 import FEED, FULL, GREY, dot, figure, graph, half, math, page, says, tint, words

H = 3.4
BANDS = [(60, 1000, "minutes", "#465B73"), (2, 8, "one breath", "#2F6FB0"), (0.1, 0.4, "one blink", "#0F6868")]


@figure("t4-09-half-life-ladder", size=(FULL, H), aspect="auto", kind="graph",
        alt="A falling, nearly straight line of the half-life of ethane against the temperature, on a scale of powers of ten: nearly five minutes at 600 "
            "degrees, 6 seconds at 700, 0.27 seconds at 800, 0.07 at 850 and 0.02 seconds at 900. Bands show minutes, one breath and one blink of an eye.")
def views(c):
    page(c, FULL, H)
    names = ["0.01", "0.1", "1", "10", "100", "1000"]
    g = graph(c, (1.5, 1.35, 11.0, 7.4), (600, 900), (-2, 3), [600, 650, 700, 750, 800, 850, 900], [-2, -1, 0, 1, 2, 3], "temperature in °C", "half-life in s", yticklabels=names)
    for a, b, name, ink in BANDS:
        x0, y0 = g(600, math.log10(a))
        x1, y1 = g(900, math.log10(b))
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(ink, 0.85), color=None, layer=0)
        words(c, 11.15, (y0 + y1) / 2, name, pos="right", colour=ink)
    c.path([g(t, math.log10(half(t))) for t in range(600, 901, 5)], color=FEED, width=1.9)
    for t, s, name in ((600, 1, "nearly 5 min"), (700, 1, "6.1 s"), (800, 1, "0.27 s"), (850, -1, "0.07 s"), (900, -1, "0.02 s")):
        p = g(t, math.log10(half(t)))
        dot(c, *p, colour=FEED)
        words(c, p[0] + 0.2 * s, p[1] + 0.22 * s, name, pos="right" if s > 0 else "left")
    assert 4 < half(600) / 60 < 5
    words(c, 11.15, 2.0, ["a cracker:", "750 to 900 °C"], pos="right", colour=GREY)
    says(c, 13.2, 0.25, "model of ours")
