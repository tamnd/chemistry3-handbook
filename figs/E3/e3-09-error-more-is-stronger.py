"""E3, Chapter 9, fig:nos-error-stronger. The strength of a smell against the amount, with the power 0.6."""

from _e3_09 import FULL, HOT, SMELL, cross, figure, graph, hook, np, page, words


@figure("e3-09-error-more-is-stronger", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The strength against the amount, both compared with a first sample. A dashed straight line goes to ten at ten times the amount "
            "and has a cross. A curve gets flatter and is at four there.")
def stronger(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 10.6), (0, 10.6), (2.6, 1.25, 11.6, 6.1), [0, 2, 4, 6, 8, 10], [0, 2, 4, 6, 8, 10], "times as much of the odorant", "times as strong")
    f.trace([0, 10], [0, 10], HOT, 1.8, "dashed")
    xs = np.linspace(0, 10, 200)
    f.trace(xs, xs ** 0.6, SMELL, 2.2)
    assert round(10 ** 0.6, 1) == 4.0
    x, y = f.P((5.2, 8.3))
    cross(c, x - 0.75, y, 0.16)
    words(c, x - 0.45, y, "ten times", "right", HOT)
    x, y = f.P((8.0, 2.2))
    hook(c, x - 1.0, y, 0.18)
    words(c, x - 0.7, y, "four times", "right", SMELL)
