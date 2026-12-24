"""P6, Chapter 5, fig:stp-co2-parts. The parts of the heat capacity of carbon dioxide on top of each other."""

from _p6_05 import ENERGY, FILL, FULL, GREY, MANY, SMALL, STORE, WAY, graph, heat_of_co2, page, tint, words

from chb.figlib import figure


@figure("p6-05-co2-in-parts", size=(FULL, 3.3), kind="graph",
        alt="Bands on top of each other from 200 to 400 kelvin: flying 1.5, turning 1, pushing 1, all flat. Above them the two "
            "bends, a wedge that grows from 0.39 to 1.26, and a thin wedge for the two stretches that reaches 0.2. The sum goes "
            "from 3.89 to 4.97.")
def f(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.4, 1.35, 9.2, 7.9), (200, 400), (0, 5.3), [200, 250, 300, 350, 400], [0, 1, 2, 3, 4, 5], "$T$ / K", "$C_p$ / $R$")
    ts = [200 + 5 * i for i in range(41)]
    low = [0.0] * len(ts)
    parts = [("flying", WAY, lambda t: 1.5), ("turning", MANY, lambda t: 1.0), ("pushing", STORE, lambda t: 1.0),
             ("the two bends", ENERGY, lambda t: heat_of_co2(t)[1]), ("the two stretches", "ink", lambda t: sum(heat_of_co2(t)[2:]))]
    for name, color, fn in parts:
        up = [a + fn(t) for a, t in zip(low, ts)]
        c.path([g(t, v) for t, v in zip(ts, up)] + [g(t, v) for t, v in zip(ts[::-1], low[::-1])], closed=True, width=0.7,
               color=color, fill=tint(color, 0.75 if color != "ink" else 0.45), layer=FILL)
        y = g(400, (low[-1] + up[-1]) / 2)[1]
        words(c, 9.4, y, name, pos="right", color=color)
        words(c, 13.1, y, f"{fn(400):.2f}" if fn(400) != int(fn(400)) and color != WAY else f"{fn(400):g}", pos="left", size=SMALL, color=GREY)
        low = up
    assert abs(low[-1] - 4.973) < 0.001
    words(c, 13.1, g(0, 5.3)[1] + 0.05, "at 400 K", pos="left", size=SMALL, color=GREY)
