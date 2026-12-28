"""Q2, Chapter 6, fig:ens-check-sign. Check question: an invented reaction whose computed constant is too large in the cold."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, R, figure, filled, graph, log, page, ring, words

H = 2.8
E, S, OFF = -40.0, -30.0, -9.0                       # kJ/mol, J/(mol K), and the error in the energy: invented


def ten(t, e):
    return (-1000 * e / (R * t) + S / R) / log(10)


@figure("q2-06-check-sign-of-the-misfit", size=(FULL, H), kind="graph",
        alt="A graph of the logarithm of a constant against 1000 divided by the temperature. Filled points from a table and open points from a computation lie on two straight lines. At the hot end on the left the lines nearly meet, at the cold end on the right "
            "the open points lie higher.")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.35, 12.9, 6.1), (0, 3.5), (-2, 8), [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], [-2, 0, 2, 4, 6, 8], r"1000 K$/T$", "$K_p$ of an invented reaction",
              yticklabels=["$10^{-2}$", "1", "$10^2$", "$10^4$", "$10^6$", "$10^8$"])
    for e, color in ((E, "ink"), (E + OFF, HYBRID)):
        c.path([g(x, (-e * x + S) / R / log(10)) for x in (0.0, 3.4)], color=color, width=1.0, **({"dash": "dashed"} if color == "ink" else {}))
        for x in (1.0, 1.5, 2.0, 2.5, 3.0, 3.35):
            (filled if color == "ink" else ring)(c, g(x, ten(1000 / x, e)))
    words(c, *g(0.3, 6.9), "open: computed", pos="right", size=SMALL, color=HYBRID)
    words(c, *g(0.3, 5.9), "filled: from the table", pos="right", size=SMALL)
    words(c, *g(0.75, -1.5), "hot", pos="right", size=SMALL, color=GREY)
    words(c, *g(3.3, -1.5), "cold", size=SMALL, color=GREY)
