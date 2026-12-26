"""T2, Chapter 3, fig:cdc-profile-in-a-shell. A flat layer and a round coat, both 5 cm thick, between 100 K and 0 K."""

from _t2_03 import FULL, GREY, HEAT, degrees, falls, figure, graph, math, page, pipe, says, under, words

INNER, COAT = 1.0, 5.0                                              # cm; a thin pipe, so that the bend is easy to see


@figure("t2-03-profile-in-a-shell", size=(FULL, 2.9), kind="graph",
        alt="A graph of the temperature against the way through a coat of 5 centimetres. The flat layer has a straight line. The round coat has a curve that "
            "falls steeply near the pipe and gently far out, under the straight line.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.3, 1.4, 12.6, 6.2), (0, 5), (0, 108), [0, 1, 2, 3, 4, 5], [0, 50, 100], "way through the coat in cm", "degrees above the outer face")
    under(c, g, lambda x: 100 * (1 - math.log((INNER + x) / INNER) / math.log((INNER + COAT) / INNER)), 0, 5, HEAT, k=0.93)
    c.path([g(0, 100), g(5, 0)], color=GREY, width=1.6, dash="dashed")
    c.path([g(x / 40, 100 * (1 - math.log(1 + x / 40 / INNER) / math.log(1 + COAT / INNER))) for x in range(201)], color=HEAT, width=2.2)
    words(c, *g(2.7, 53), "flat layer", pos="right", colour="mutedtext")
    words(c, *g(0.95, 20), ["round coat on a pipe", "with a radius of 1 cm"], pos="right", colour=HEAT)
    says(c, 13.2, 0.25, "computed")
