"""A3, Chapter 5, fig:glw-check-light. For the check question: the light behind four cups."""

from _a3_05 import IN, NARROW, graph, page, rect, words

from chb.figlib import figure


@figure("a3-05-check-missing-light", size=(NARROW, 2.5), kind="graph",
        alt="Four upright bars on a scale from 0 to 100 percent, one for the light behind each cup. A has 99.8, B 97.7, C "
            "79.4 and D 50.1.")
def fig(c):
    page(c, NARROW, 2.5)
    f = graph(c, (1.5, 1.2, 11.7, 5.3), (0, 4), (0, 100), (), (0, 50, 100), "", "light behind the cup / \\%")
    for i, (n, a) in enumerate((("A", 0.001), ("B", 0.01), ("C", 0.1), ("D", 0.3))):
        v = 100 * 10 ** -a
        (x, y), (_, z) = f(i + 0.5, v), f(0, 0)
        rect(c, x - 0.65, z, x + 0.65, y, color=IN, fill=IN, k=0.7)
        words(c, x, y + 0.28 if a > 0.05 else y - 0.35, f"{v:.1f}")
        words(c, x, z - 0.4, "cup " + n)
