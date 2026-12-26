"""P6, Chapter 10, fig:vir-warm. The hole and the hill at 200 K."""

from _p6_10 import FACTOR, FULL, GREY, SMALL, areas, graph, hole_and_hill, page, rect, words

from chb.figlib import figure


@figure("p6-10-warm-the-pair", size=(FULL, 2.8), kind="graph",
        alt="A curve against the distance with a grey hole down to minus 0.1 and a coloured hill up to 0.12 square "
            "nanometres. Two bars beside it compare the hole with 47.6 and the hill with 97.2, and the second virial "
            "coefficient is minus 49.7 cubic centimetres per mole.")
def fig(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.6, 1.3, 8.3, 5.9), (0, 1.0), (-0.12, 0.14), (0, 0.2, 0.4, 0.6, 0.8, 1.0), (-0.1, -0.05, 0, 0.05, 0.1), "distance $r$ / nm", "$f(r)\\,r^2$ / nm²")
    hole_and_hill(c, f, 200, 1.0)
    words(c, *f(0.7, 0.115), "200 K")
    hole, hill = areas(200)
    assert (round(hole, 1), round(hill, 1), round(hole - hill, 1)) == (47.6, 97.2, -49.7)
    for x, v, name, color in ((9.4, hole, "hole", GREY), (10.9, hill, "hill", FACTOR)):
        rect(c, x, 1.9, x + 0.9, 1.9 + 0.032 * v, color=color, fill=color, k=0.72)
        if color == GREY:
            for i in range(1, 6):
                c.segment((x + 0.15 * i, 1.9), (x + 0.15 * i, 1.9 + 0.032 * v), color=GREY, width=0.5)
        words(c, x + 0.45, 1.9 + 0.032 * v + 0.28, f"{v:.1f}")
        words(c, x + 0.45, 1.55, name, color=color)
    words(c, 10.6, 5.9, "$B$ = −49.7 cm³/mol")
    words(c, 10.6, 0.55, "areas in cm³/mol", size=SMALL, color=GREY)
