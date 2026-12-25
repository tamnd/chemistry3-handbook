"""O3, Chapter 8, fig:kie-problem-temperature. A model reaction at five temperatures, and the law."""

from _o3_08 import CELSIUS, FULL, HEAVY, STEEP, curve, dot, figure, graph, largest, model, page, say
@figure("o3-08-problem-effect-at-five-temperatures", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph of the effect against the temperature. Full points of the model fall from 15.5 at 0 degrees Celsius to 11.6, 9.1, 7.4 and 6.2 at "
            "100. A dashed curve of the law lies lower and falls less, from 8.2 to 4.7.")
def five_temperatures(c):
    page(c, FULL, 2.7)
    f = graph(c, (1.0, 1.1, 13.0, 6.0), (-5, 105), (0, 18), "temperature in °C", "$k_\\mathrm{H}/k_\\mathrm{D}$", list(CELSIUS), [0, 3, 6, 9, 12, 15, 18])
    curve(c, f, lambda t: largest(2900, 2100, t), 0, 100, dash="dashed")
    for t, v in zip(CELSIUS, STEEP, strict=True):
        dot(c, f, t, v, f"${v}$", "above right", HEAVY)
    p = f(27, 4.9)
    say(c, p[0], p[1], "the law", "accent", "right")
    model(c, 12.9, 6.45)
