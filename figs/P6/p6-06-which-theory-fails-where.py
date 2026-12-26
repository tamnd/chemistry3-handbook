"""P6, Chapter 6, fig:oph-tries. Three simple tries beside the measured points."""

from _p6_06 import EVEN, FACTOR, FULL, GREY, ODD, SMALL, curve, even, graph, odd, one_kind, page, points, words

from chb.figlib import figure

TRIES = (("all levels", one_kind, FACTOR, None, "far too early"), ("only even $J$", lambda t: even(t)[2], EVEN, None, "far too high"),
         ("only odd $J$", lambda t: odd(t)[2], ODD, "dashed", "too late"))


@figure("p6-06-which-theory-fails-where", size=(FULL, 2.5), kind="graph",
        alt="Three panels with the same points from 0 to 350 kelvin. All levels: the line has a hump at 69 kelvin, far too early. Only "
            "even J: the line starts later but goes to 1.47, far too high. Only odd J: the line starts too late and lies under the "
            "points.")
def f(c):
    page(c, FULL, 2.5)
    assert round(max(even(t)[2] for t in range(100, 250)), 2) == 1.47
    for i, (name, fn, color, dash, fault) in enumerate(TRIES):
        x = 0.95 + 4.3 * i
        g = graph(c, (x, 1.25, x + 3.55, 5.0), (0, 350), (0, 1.6), [0, 100, 200, 300], [0, 0.5, 1, 1.5], "$T$ / K", None)
        curve(c, g, fn, 6, 350, color, dash=dash)
        points(c, g, r=0.05, high=345)
        words(c, x + 1.77, 5.95, name, color=color)
        words(c, x + 1.77, 5.45, fault, size=SMALL, color=GREY)
