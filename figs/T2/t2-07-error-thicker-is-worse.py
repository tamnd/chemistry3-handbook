"""T2, Chapter 7, fig:hxr-error-thicker-is-worse. The heat that is left against the thickness of a steel wall."""

from _t2_07 import COLD, FULL, HEAT, figure, graph, page, says, whole, words


@figure("t2-07-error-thicker-is-worse", size=(FULL, 2.9), kind="graph",
        alt="The heat in percent against the thickness of the steel from 0 to 5 millimetres. With fast water on both sides it falls from 100 to 56 percent. With air on one side it "
            "stays above 98 percent.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.5, 9.0, 6.0), (0, 5), (0, 110), [0, 1, 2, 3, 4, 5], [0, 25, 50, 75, 100], "steel in mm", "heat in percent")
    for bad, ink, word in ((50, COLD, ["water and air:", "the wall hardly matters"]), (5000, HEAT, ["fast water on both sides:", "the wall matters"])):
        f = lambda d, b=bad: 100 * whole(5000, b, d / 1000) / whole(5000, b, 1e-12)            # noqa: E731
        c.path([g(i / 20, f(i / 20)) for i in range(101)], color=ink, width=2.4)
        words(c, 9.25, g(0, f(5))[1], word, pos="right", colour=ink)
    says(c, 13.2, 0.25, "computed")
