"""B1, Chapter 8, fig:mmk-four. Four ways in which the law ends, each beside the law as a dashed line."""

import math

from _b1 import PROTEIN, page
from _b1_08 import brake_run, law, letter, line, lived, say, small
from chb.figlib import FULL, figure


def exact(e, s=1.0, km=1.0):
    """The full pockets when the substrate in them is missing in the water."""
    b = e + s + km
    return (b - math.sqrt(b * b - 4 * e * s)) / 2


@figure("b1-08-four-ways-to-fail", size=(FULL, 3.5), kind="graph",
        alt="Four small graphs, each with a dashed line for the law and a solid one. a, rate against enzyme: the solid line falls behind the straight dashed one. b, product against time: the solid line begins flat and "
            "then runs beside the dashed one. c, rate against substrate: an S beside a dashed curve. d, product against time: the solid line stops growing below the dashed one.")
def draw(c):
    page(c, FULL, 3.5)
    w, h = 5.1, 2.75
    spots = {"a": (0.9, 5.25), "b": (7.6, 5.25), "c": (0.9, 0.85), "d": (7.6, 0.85)}
    assert abs(exact(1.0) - 0.382) < 0.001
    plots = {
        "a": ((0, 3), (0, 1.6), lambda e: law(1.0) * e, exact, "enzyme", "rate", "much enzyme"),
        "b": ((0, 6), (0, 6.2), lambda t: t, lambda t: t - (1 - math.exp(-t)), "time", "product", "the first moment"),
        "c": ((0, 5), (0, 1.05), law, lambda s: s ** 2.7 / (1 + s ** 2.7), "substrate", "rate", "an S"),
        "d": ((0, 200), (0, 84), lambda t: brake_run(t), lambda t: brake_run(lived(t, 1, 40)), "time", "product", "a dying enzyme"),
    }
    for name, (x, y) in spots.items():
        xr, yr, dashed, solid, below, side, words = plots[name]
        at = small(c, x, y, w, h, xr, yr)
        line(c, at, dashed, *xr, colour="ink", width=1.1, dash="dashed", n=80)
        line(c, at, solid, *xr, colour=PROTEIN, width=2.2, n=80)
        letter(c, x, y + h + 0.32, name)
        say(c, (x + 0.4, y + h + 0.32), words, gap=0)
        say(c, (x + w / 2, y), below, "below", "mutedtext", gap=3)
        c.text((x - 0.1, y + h / 2), r"\rotatebox{90}{" + side + "}", pos="left", color="mutedtext", gap=2)
