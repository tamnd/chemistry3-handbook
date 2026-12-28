"""T2, Chapter 5, fig:cnv-film-as-if. The computed temperature at the wall of the pipe, and the still film that carries as much heat."""

from _t2 import HEAT, STILL, WATER, hatch, says, words
from _t2_05 import BACK, FILM_MODEL, graph, page, rect, warm

from chb.figlib import FULL, figure


@figure("t2-05-film-as-if", size=(FULL, 3.0), kind="graph",
        alt="The temperature against the distance from the wall. The computed line falls steeply at the wall and bends into a long flat "
            "tail. A straight dashed line has the same steepness at the wall and reaches the temperature of the water at 0.16 "
            "millimetres.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.5, 9.4, 6.6), (0, 1.0), (0, 11), [0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 5, 10], "distance from the wall in mm", "°C above the water")
    x = g(FILM_MODEL, 0)[0]
    hatch(c, 1.5, 1.5, x, 6.6, edge=False)
    rect(c, x, 1.5, 9.4, 6.6, colour=None, fill=WATER, k=0.92, width=0, layer=BACK)
    c.path([g(0, 10), g(FILM_MODEL, 0), g(1.0, 0)], color=STILL, width=1.8, dash="dashed")
    c.path([g(s, 10 * warm(s)) for s in [k / 200 for k in range(201)]], color=HEAT, width=2.2)
    words(c, 5.2, 3.5, "what a thermometer would read", colour=HEAT)
    c.arrow((4.6, 3.25), g(0.31, 2.1), color=HEAT, width=0.7)
    words(c, 5.6, 5.9, "both lines are equally steep here", colour="ink")
    c.arrow((3.1, 5.85), g(0.018, 9.3), color="ink", width=0.7)
    words(c, 9.8, 6.2, "as if a still film", pos="right", colour=STILL)
    words(c, 9.8, 5.8, "lay on the wall", pos="right", colour=STILL)
    words(c, 9.8, 4.75, "Same heat, same slope", pos="right")
    words(c, 9.8, 4.35, "at the wall.", pos="right")
    words(c, 9.8, 3.3, "The real line has", pos="right")
    words(c, 9.8, 2.9, "a long tail: half a", pos="right")
    words(c, 9.8, 2.5, "millimetre from the", pos="right")
    words(c, 9.8, 2.1, "wall 1.5 °C are left.", pos="right")
    assert round(10 * warm(0.5), 1) == 1.5
    says(c, 13.2, 0.35, "computed")
