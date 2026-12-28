"""T3, Chapter 1, fig:www-error-it-was-long-ago. The waste of the process falls, and the old dump leaks on."""

import math

from _t3 import GONE, MASS, page, says, words
from _t3_01 import graph
from chb.figlib import FULL, figure


def process_(t):
    """What the running process loses in tonnes a year, invented."""
    return 100 * math.exp(-(t - 1970) / 16.7)


def dump(t):
    """What the closed dump loses in tonnes a year, invented."""
    return 25 * math.exp(-(t - 1970) / 88)


@figure("t3-01-error-it-was-long-ago", size=(FULL, 2.75), kind="graph",
        alt="A graph from 1970 to 2020. The waste of the running process falls in steps from 100 to 5 tonnes a year. The leak of "
            "the old dump falls slowly from 25 to 14 tonnes. The two lines cross shortly before the year 2000.")
def views(c):
    page(c, FULL, 2.75)
    f = graph(c, (1.4, 1.25, 12.8, 5.6), (1970, 2020), (0, 110), range(1970, 2021, 10), range(0, 101, 25), "", "tonnes in one year")
    f.curve(process_, 1970, 2020, color=MASS, width=1.8)
    f.curve(dump, 1970, 2020, color=GONE, width=1.8, dash="dashed")
    words(c, *f(1980, 70), "the running process", pos="right", colour=MASS)
    words(c, *f(2002, 28), "the dump that is closed", pos="right", colour=GONE)
    says(c, 13.2, 0.25, "invented")
