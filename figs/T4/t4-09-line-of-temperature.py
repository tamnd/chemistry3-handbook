"""T4, Chapter 9, fig:crk-line-of-temperature. The temperature of the gas on its way through the furnace and the cooler."""

from _t4_09 import FULL, GREY, STEAM, figure, graph, math, page, says, tint, words

H = 3.1


def gas(t):
    """Our own form: 600 °C before the furnace, 850 °C at its end after 0.25 s, and then a fall towards 350 °C."""
    if t < 0:
        return 600.0
    if t < 0.25:
        return 600 + 250 * (1 - math.exp(-t / 0.09)) / (1 - math.exp(-0.25 / 0.09))
    return 350 + 500 * math.exp(-(t - 0.25) / 0.012)


@figure("t4-09-line-of-temperature", size=(FULL, H), aspect="auto", kind="graph",
        alt="The temperature of the gas against the time. It enters the furnace at 600 degrees, climbs to 850 degrees in a quarter of a second, and falls "
            "in some hundredths of a second below 400 degrees in the cooler.")
def views(c):
    page(c, FULL, H)
    g = graph(c, (1.4, 1.35, 12.6, 6.8), (-0.05, 0.45), (200, 1000), [0, 0.1, 0.2, 0.3, 0.4], [200, 400, 600, 800, 1000], "time in s", "temperature in °C")
    for a, b, ink, name in ((0, 0.25, "#D9480F", "the furnace"), (0.25, 0.35, STEAM, "the cooler")):
        p, q = g(a, 200), g(b, 1000)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(ink, 0.87), color=None, layer=0)
        words(c, p[0] + 1.0 if a == 0 else (p[0] + q[0]) / 2, 6.45, name, colour=ink)
    ts = [-0.05 + 0.002 * k for k in range(151)] + [0.2501 + 0.001 * k for k in range(200)]
    c.path([g(t, gas(t)) for t in sorted(ts)], color="#B91C1C", width=2.0)
    words(c, *g(0.01, 555), "600 °C", pos="right")
    words(c, *g(0.243, 905), "840 to 860 °C", pos="left")
    words(c, *g(0.36, 590), ["the heat makes", "steam"], pos="right", colour=STEAM)
    c.path([g(0.357, 560), g(0.285, 420)], color=GREY, width=0.8, arrow="->")
    says(c, 13.2, 0.25, "model of a plant")
