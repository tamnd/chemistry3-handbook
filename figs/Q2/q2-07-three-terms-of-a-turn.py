"""Q2, Chapter 7, fig:cnf-three-terms. The fitted curve of butane (NIST CCCBDB) and its three largest terms. The heights are in _q2_07.fitted."""
from _q2_07 import EXACT, FULL, GREY, HYBRID, MEASURED, XTB, cos, figure, fitted, graph, np, page, radians, through, words

V = ((1, 2.89, HYBRID, "one hill, 2.9"), (2, 0.51, EXACT, "two hills, 0.5"), (3, 13.71, XTB, "three hills, 13.7"))


@figure("q2-07-three-terms-of-a-turn", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A graph with the angle of the middle bond of butane from minus 180 to 180 degrees to the right and the energy from 0 to 18 kJ/mol upwards. The black fitted curve has a top of 16.6 at 0 degrees, tops of 15.2 at 120 degrees and valleys of 2.9 near 60 degrees. A curve with three equal hills of 13.7, a flat one with one hill of 2.9 and one with two hills of 0.5 stand under it.")
def terms(c):
    page(c, FULL, 3.1)
    f = graph(c, (1.0, 1.15, 9.4, 7.0), (-180, 180), (0, 18), range(-180, 181, 60), range(0, 19, 3), "angle of the middle bond, degrees", "energy, kJ/mol")
    xs = np.linspace(-180, 180, 241)
    for n, h, col, name in V:
        ys = [h / 2 * (1 - cos(n * radians(x - 180))) for x in xs]
        through(c, f, list(zip(xs, ys)), color=col, width=1.4)
        words(c, 9.75, f(0, {1: 2.6, 2: 0.6, 3: 12.6}[n])[1], name, pos="right", gap=0, color=col)
    through(c, f, [(x, fitted(x)) for x in xs], color=MEASURED, width=2.0)
    words(c, 9.75, f(0, 16.3)[1], "the fitted curve", pos="right", gap=0, color=MEASURED)
    words(c, 9.75, f(0, 15.0)[1], "(all six terms)", pos="right", gap=0, color=GREY)
    assert abs(fitted(0) - 16.56) < 0.05 and abs(fitted(120) - 15.19) < 0.05
