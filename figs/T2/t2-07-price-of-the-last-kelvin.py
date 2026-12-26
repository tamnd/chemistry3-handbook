"""T2, Chapter 7, fig:hxr-price-of-the-last-kelvin. The plates of the dairy against the step that is left."""

from _t2_07 import FULL, HEAT, MARK, MILK, STEEL, figure, graph, page, says, words


@figure("t2-07-price-of-the-last-kelvin", size=(FULL, 3.0), kind="graph",
        alt="The area of the plates against the step from 2 to 20 kelvin. The curve is low at 14 kelvin with 3.1 square metres, 7.0 at 7 kelvin, 14.8 at 3.5 kelvin and 25 at 2.1 kelvin.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.5, 9.2, 6.4), (0, 20), (0, 28), [0, 5, 10, 15, 20], [0, 5, 10, 15, 20, 25], "step that is left in K", "plates in m²")
    f = lambda s: MILK * (70 / s - 1) / 5000                        # noqa: E731
    c.path([g(1.95 + 18.05 * i / 160, f(1.95 + 18.05 * i / 160)) for i in range(161)], color=STEEL, width=2.4)
    for s, share in ((14, 80), (7, 90), (3.5, 95), (2.1, 97)):
        p = g(s, f(s))
        c.circle(p, 0.1, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
        words(c, p[0] + (0.2 if s < 10 else 0.5), p[1] + (0.25 if s < 10 else 0.4), f"{share} \\% back: {f(s):.1f} m²", pos="right" if s < 10 else "center", colour=HEAT)
    words(c, 9.6, 3.2, ["The heat to buy goes", "with the step: a point", "further to the left", "saves heat and", "costs steel."], pos="right", colour="mutedtext")
    says(c, 13.2, 0.25, "computed")
