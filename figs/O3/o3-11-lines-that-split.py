"""O3, Chapter 11, fig:ipr-lines-that-split. One substance in two families of liquids; invented numbers."""

from _o3_11 import GREY, INKS, STRUT, dots, graph, model, page, words
from chb.figlib import FULL, figure


@figure("o3-11-lines-that-split", size=(FULL, 2.45), kind="graph",
        alt="Two parallel rising lines of points against Y. The upper one belongs to liquids that push from behind, the lower one to liquids that do not. A dashed line at one Y meets both, and the two rates differ by a factor of six.")
def views(c):
    page(c, FULL, 2.45)
    f = graph(c, (1.5, 1.35, 9.4, 5.1), (-2, 3), (-2, 2), "ionising power $Y$", r"$\lg(k/k_0)$", range(-2, 4), range(-2, 3))
    for up, ink, dash, xs, hollow in ((0.0, INKS[0], "solid", (-1.7, -0.8, 0, 0.6, 1.3, 2.1), False), (-0.8, INKS[2], "dashed", (-1.2, -0.3, 0.8, 1.7, 2.7), True)):
        f.curve(lambda y, up=up: up + 0.45 * y, -1.9, 2.9, color=ink, width=1.4, dash=dash)
        dots(c, f, xs, [up + 0.45 * y + e for y, e in zip(xs, (0.05, -0.05, 0, 0.05, -0.04, 0.03), strict=False)], ink, hollow=hollow)
    f.curve(([1.0, 1.0], [-2, 0.45]), color=GREY, width=0.9, dash="dotted")
    c.arrow(tuple(f(1.0, -0.28)), tuple(f(1.0, 0.38)), color="ink", width=1.0, both=True)
    c.text(tuple(f(0.93, 0.02)), STRUT + "6 times", pos="left", gap=0, size="footnotesize")
    assert round(10 ** 0.8) == 6
    words(c, 9.7, f(0, 1.3)[1], "pushes from behind", INKS[0])
    words(c, 9.7, f(0, 0.5)[1], "does not push", INKS[2])
    model(c, 13.3, 0.25)
