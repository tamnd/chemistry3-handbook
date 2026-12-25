"""P6, Chapter 8, fig:qui-lab-curve. Where the thermometer should end, for each mass of cold salt."""

from _p6_08 import FACTOR, FULL, GREY, MANY, R, SMALL, WAY, curve, graph, page, words

from chb.figlib import figure

BRINE, WARM, COLD = 200 * 3.27, 22.0, 5.0  # J/K, and the two temperatures in degrees Celsius


@figure("p6-08-lab-temperature-curve", size=(FULL, 2.9), kind="graph",
        alt="The mass of cold salt from 0 to 160 grams, the last temperature from 22 down to 17 degrees. Three falling lines. For 6R they end"
        " at 21.0, 20.0 and 19.2 degrees for 50, 100 and 150 grams. The line of 3R lies above, the one of 9R below.")
def f(c):
    page(c, FULL, 2.9)

    def end(m, k):
        salt = m * k * R / 58.44
        return (BRINE * WARM + salt * COLD) / (BRINE + salt)

    g = graph(c, (1.3, 1.35, 12.0, 6.4), (0, 160), (17, 22.4), [0, 50, 100, 150], range(17, 23), "cold salt in g", "last temperature in °C")
    c.segment(g(0, WARM), g(160, WARM), color=GREY, width=0.9, dash="dashed")
    for k, color, dash in ((3, WAY, "dashed"), (6, FACTOR, None), (9, MANY, "dashed")):
        curve(c, g, lambda m, k=k: end(m, k), 0, 160, color, width=2.2 if k == 6 else 1.5, dash=dash)
        words(c, *g(162, end(160, k)), f"${k}R$", pos="right", color=color)
    for m in (50, 100, 150):
        x, y = g(m, end(m, 6))
        c.segment((x, y - 0.16), (x, y + 0.16), color=FACTOR, width=2.0)
        words(c, x + 0.15, y + (0.17 if m == 50 else 0.32), f"{end(m, 6):.1f}", pos="right", color=FACTOR)
    assert [f"{end(m, 6):.1f}" for m in (50, 100, 150)] == ["21.0", "20.0", "19.2"]
    words(c, *g(3, 17.45), "computed, not measured", pos="right", size=SMALL, color=GREY)
