"""E3, Chapter 8. The hydration of two anthocyanins."""

from _e3_08 import FULL, GREY, RED, VIOLET, dashed, dot, figure, graph, np, page, words


@figure("e3-08-forms-against-ph", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The share that is still red against the pH from 0 to 7, for two pigments. The bare one falls to one half at pH "
             "2.1, the one with a lid at pH 4.4. At pH 3 the first has 11 percent and the second 96 percent.")
def forms_against_ph(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 7), (0, 1), (1.2, 1.15, 13.0, 6.0), range(8), (0, 0.5, 1), "pH", "share that has not taken up water", yl=("0", "0.5", "1"))
    x = np.linspace(0, 7, 200)
    dashed(c, f.P((3, 0)), f.P((3, 1)))
    for pk, color in ((2.1, RED), (4.4, VIOLET)):
        f.trace(x, 1 / (1 + 10 ** (x - pk)), color, 2.2)
        dot(c, f.P((pk, 0.5)), "full", color)
        dashed(c, f.P((pk, 0)), f.P((pk, 0.5)), color)
    words(c, *f.P((1.95, 0.42)), "bare, 2.1", pos="left", color=RED)
    words(c, *f.P((4.6, 0.55)), "with a lid, 4.4", pos="right", color=VIOLET)
    words(c, *f.P((3.08, 0.2)), "0.11", pos="right", color=RED)
    words(c, *f.P((3.08, 0.86)), "0.96", pos="right", color=VIOLET)
