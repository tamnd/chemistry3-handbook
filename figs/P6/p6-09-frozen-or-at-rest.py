"""P6, Chapter 9, fig:lef-frozen-or-rest. The time of one turn in pure ice, measured above 100 K and continued into the cold."""

from _p6_09 import (
    FACTOR,
    FULL,
    GREY,
    MANY,
    MEASURED,
    SMALL,
    exp,
    graph,
    log,
    measured,
    page,
    words,
)
from chb.figlib import figure

# K and seconds, one direction of the crystal, from buckingham2017
SEEN = ((145, 0.7436), (137, 2.029), (130, 7.23), (120, 41.5), (115, 121), (110, 435), (105, 1608), (102, 3997))


def wait(t):
    """The time of one turn in seconds, with a hill of 0.256 eV and 4000 s at 102 K."""
    return 4000 * exp(0.256 / 8.617333e-5 * (1 / t - 1 / 102))


assert all(0.7 < wait(t) / s < 1.4 for t, s in SEEN), [wait(t) / s for t, s in SEEN]
assert 20 < wait(72) / 3.156e7 < 26


@figure("p6-09-frozen-or-at-rest", size=(FULL, 3.0), kind="graph",
        alt="Temperature from 60 to 150 kelvin, time of one turn from a tenth of a second to ten million million seconds, each step ten "
            "times. Eight dots rise from 0.74 seconds at 145 kelvin to 3997 seconds at 102 kelvin. A dashed line goes on to about twenty "
            "years at 72 kelvin and 90000 years at 60 kelvin.")
def f(c):
    page(c, FULL, 3.0)
    lg = lambda v: log(v) / log(10)
    marks = ((1, "1 second"), (3600, "1 hour"), (3.156e7, "1 year"), (3.156e10, "1000 years"))
    g = graph(c, (2.6, 1.35, 12.6, 7.0), (58, 150), (-1, 13.2), [60, 70, 80, 90, 100, 110, 120, 130, 140, 150], [lg(v) for v, _ in marks],
              "$T$ / K", "", yticklabels=[r"\text{" + s + "}" for _, s in marks])
    g.curve(lambda t: lg(wait(t)), 102, 148, color=FACTOR, width=1.8)
    g.curve(lambda t: lg(wait(t)), 59.5, 102, color=FACTOR, width=1.6, dash="dashed")
    measured(c, [g(t, lg(s)) for t, s in SEEN], r=0.09)
    words(c, *g(116, 3.9), "measured", pos="right", color=MEASURED)
    words(c, *g(84, 8.9), "nobody has measured here", pos="right", color=FACTOR)
    c.segment(g(72, -1), g(72, lg(wait(72))), color=MANY, width=1.0)
    c.circle(g(72, lg(wait(72))), 0.1, color=MANY, fill="white", width=1.4)
    words(c, *g(73, 0.4), "72 K: some twenty years for one turn", pos="right", size=SMALL, color=MANY)
    words(c, 2.6, 7.35, "time for one turn", size=SMALL, color=GREY, pos="right")
