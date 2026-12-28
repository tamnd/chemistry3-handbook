"""M2, Chapter 8, fig:mse-error. The idea that all solids conduct better when they are hot, beside copper and silicon."""

from _m2_08 import ANTI, BOND, FULL, figure, np, page, pl, say

COPPER, SILICON = 4.04e-3, 75e-3                                       # per kelvin at 20 C (wikipediaresistivityphysics2026)
assert round(100 * (1 - 1 / (1 + 10 * COPPER))) == 4


@figure("m2-08-error-hot-metal-conducts-better", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of the conductivity against the temperature. The left one is crossed out: one rising line for all solids. In the right one the curve of silicon rises to twice its "
            "value from 20 to 29 degrees, and the line of copper falls a little.")
def error(c):
    page(c, FULL, 2.6)
    f = pl.Frame(c, (20, 30), (0, 2.4), box=(1.0, 1.4, 5.3, 5.0))
    f.axes(x="", y="", xticks=[], yticks=[])
    c.path([f(20.3, 0.6), f(29.5, 2.1)], color="muted", width=2.0)
    say(c, 3.15, 5.7, "the idea: all solids")
    c.segment((1.4, 1.7), (5.0, 4.8), color=ANTI, width=1.6)
    c.segment((1.4, 4.8), (5.0, 1.7), color=ANTI, width=1.6)
    say(c, 3.15, 0.9, "temperature")
    g = pl.Frame(c, (20, 30), (0, 2.4), box=(7.6, 1.4, 11.9, 5.0))
    g.axes(x="", y="", xticks=[20, 25, 30], yticks=[1, 2])
    t = np.linspace(20, 30, 50)
    c.path([g(x, np.exp(SILICON * (x - 20))) for x in t], color=BOND, width=2.0)
    c.path([g(x, 1 / (1 + COPPER * (x - 20))) for x in t], color=ANTI, width=2.0)
    say(c, 12.0, g(30, 2.1)[1], "silicon", pos="right", color=BOND)
    say(c, 12.0, g(30, 0.96)[1], "copper", pos="right", color=ANTI)
    say(c, 9.75, 5.7, "conductivity, 1 at 20 °C")
    say(c, 9.75, 0.45, "temperature in °C")
