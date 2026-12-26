"""M1, Chapter 8, fig:cei-two-lines-cross. Heat that is given off against the price of the lost freedom, for styrene."""

from _m1_08 import COLD, FULL, HOT, STYRENE, W, dot, drops, figure, graph, lines, page, words

HEAT, LOSS = -STYRENE[0], -STYRENE[1] / 1000
assert (HEAT, LOSS) == (70.0, 0.104)


@figure("m1-08-two-lines-cross", size=(FULL, 2.75), kind="graph",
        alt="Energy against temperature from 0 to 600 degrees Celsius. A flat line at 70 kilojoules is the heat that is given off. A line that climbs from 28 to 91 is the price of the lost freedom. They cross at 400 degrees. Left of the crossing the chain grows, right of it the chain opens.")
def f(c):
    page(c, FULL, 2.75)
    box = (1.3, 1.15, W - 0.4, 6.35)
    g = graph(c, (0, 600), (0, 100), box, [0, 100, 200, 300, 400, 500, 600], [0, 20, 40, 60, 80, 100], "temperature, °C", "kJ/mol")
    top = HEAT / LOSS - 273.15
    c.segment(g(0, HEAT), g(600, HEAT), color=HOT, width=1.8)
    c.segment(g(0, 273.15 * LOSS), g(600, 873.15 * LOSS), color=COLD, width=1.8)
    drops(c, g(top, 0), g(top, HEAT), "ink")
    dot(c, g(top, HEAT), "full", "#111827", 0.1)
    words(c, *(g(20, HEAT) + (0, 0.28)), "heat that is given off", HOT, "right")
    words(c, *(g(130, 34) + (0.1, -0.1)), "price of the lost freedom", COLD, "right")
    lines(c, *g(255, 14), ["the chain grows"], "ink")
    lines(c, *g(505, 14), ["the chain opens"], "ink")
    words(c, *(g(top, HEAT) + (0.1, -0.35)), "400 °C", "ink", "right")
