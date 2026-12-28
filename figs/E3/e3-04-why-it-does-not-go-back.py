"""E3, Chapter 4, fig:egg-why-not-back. The energy of one chain on two roads. Drawn as an idea, not measured."""

from _e3_04 import FULL, INK, PROTEIN, ball, chain, figure, joined, lines, page, spline, words


@figure("e3-04-why-it-does-not-go-back", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="A line of energy drawn as an idea. From the left, a hollow with a folded ball, a high hill, a high flat place with an open "
            "chain, a low hill, and a hollow on the right that is much deeper, with a net of chains. Two arrows lead from the open "
            "chain, one back to the ball and one down to the net.")
def back(c):
    page(c, FULL, 2.9)
    line = spline([(1.0, 3.3), (1.7, 2.35), (2.6, 2.5), (3.6, 4.6), (4.5, 5.55), (5.4, 4.95), (6.4, 4.6), (7.3, 4.75), (7.9, 5.0), (8.6, 4.5), (9.6, 2.2), (10.7, 0.85), (11.8, 0.95), (12.9, 1.9)], 16)
    c.path(line, color=INK, width=2.0)
    c.arrow((0.6, 0.4), (0.6, 6.7), color=INK)
    words(c, 0.8, 6.85, "energy", pos="right")
    ball(c, 1.95, 3.2, 0.5, "plain", 0.3)
    words(c, 2.0, 1.75, "ball")
    chain(c, spline([(5.6, 5.55), (6.0, 5.95), (6.5, 5.4), (7.0, 5.9), (7.5, 5.5)]), "plain")
    words(c, 6.5, 6.6, "open chain")
    joined(c, 10.05, 0.95, 0.58, 0.42, 1.6, 0.15)
    words(c, 11.3, 0.35, "net")
    c.path(spline([(5.7, 5.2), (4.9, 6.05), (4.0, 5.85), (3.3, 4.75)]), color=PROTEIN, width=1.4, dash="dashed", arrow="->")
    c.path(spline([(7.6, 5.2), (8.3, 5.5), (9.1, 4.85), (9.75, 3.2)]), color=PROTEIN, width=1.4, arrow="->")
    lines(c, 1.0, 5.75, ("back, while no", "other holds it"), color="mutedtext")
    lines(c, 9.6, 5.1, ("on, when others", "are near"), color="mutedtext")
    lines(c, 4.6, 2.3, ("drawn as an idea,", "not measured"), color="mutedtext")
