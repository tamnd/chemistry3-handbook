"""O3, Chapter 8, fig:kie-temperature. The largest usual effect of a C-H bond from the law, from 0 to 200 degrees."""

from _o3_08 import GREY, curve, dot, figure, graph, largest, page
W, H = 4.5, 2.7


@figure("o3-08-effect-against-temperature", size=(W, H), aspect="auto", kind="graph",
        alt="A graph of the largest usual effect against the temperature. The curve falls from 8.2 at 0 degrees Celsius to 6.9 at 25, 4.7 at 100 "
            "and 3.4 at 200.")
def with_temperature(c):
    page(c, W, H)
    f = graph(c, (1.0, 1.1, 10.9, 6.0), (0, 210), (0, 10), "temperature in °C", "$k_\\mathrm{H}/k_\\mathrm{D}$", [0, 50, 100, 150, 200],
              [0, 2, 4, 6, 8, 10])
    curve(c, f, lambda t: largest(2900, 2100, t), 0, 210)
    c.segment(tuple(f(0, 1)), tuple(f(210, 1)), color=GREY, width=0.9, dash="dashed")
    c.text(tuple(f(208, 1)), "no effect", pos="above left", color="mutedtext", gap=2)
    for t in (0, 25, 100, 200):
        dot(c, f, t, largest(2900, 2100, t), f"${largest(2900, 2100, t):.1f}$", "above right", "accent", gap=3)
