"""E1, Chapter 10, fig:glu-dries-or-reacts. Three films on a scale, each with 100 g at the start."""

import math

from _e1_10 import CHAIN, GLUE_EDGE, OTHER, frame, page, words

from chb.figlib import FULL, figure


def paint(t):
    """Wall paint: 135 g become 75 g, so 100 g become 55.6 g. t goes from 0 to 1 over one day."""
    return 100 * (75 + 60 * math.exp(-24 * t / 1.1)) / 135


def oil(t):
    """Linseed oil: a slow start, then oxygen comes in. The end at 112 g is an example."""
    return 100 + 12 / (1 + math.exp(-11 * (t - 0.42))) * (1 - math.exp(-6 * t))


@figure("e1-10-dries-or-reacts", size=(FULL, 2.4), kind="graph",
        alt="Three graphs of mass in grams, each from 40 to 120, with a start at 100. Wall paint over one day: the curve falls at once and stays at 56. Linseed oil over one week: the curve "
            "is level at first and then goes up to 112. A glue from two tubes over one day: a level line at 100.")
def curves(c):
    assert round(paint(1)) == 56 and round(oil(0)) == 100 and round(oil(1)) == 112
    page(c, FULL, 2.4)
    for x, name, f, colour, marks, span in ((1.2, "wall paint", paint, CHAIN, (0, 12, 24), "hours"), (5.75, "linseed oil", oil, GLUE_EDGE, (0, 7), "days"),
                                            (10.3, "glue from two tubes", lambda t: 100, OTHER, (0, 12, 24), "hours")):
        at = frame(c, x, 1.15, 2.9, 3.4, marks, range(40, 121, 20), span, "")
        words(c, x + 1.45, 5.35, name)
        c.path([at(marks[-1] * k / 100, f(k / 100)) for k in range(101)], color=colour, width=2.0)
        c.point(at(0, 100), color=colour)
        words(c, x - 0.75, 4.9, "g")
