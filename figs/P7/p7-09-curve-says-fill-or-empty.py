"""P7, Chapter 9, fig:way-curve-says-fill-or-empty. A profile with a hump, a straight piece and a hollow, and how each place changes."""

import math

from _p7 import CATION, STRUT, page
from _p7_09 import GOOD, names

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def height(x):
    """An invented profile: half a wave as a hump, a straight fall, half a wave as a hollow. Its slope has no jump."""
    s = 0.45 * math.pi / 4                                  # the steepest slope of the wave
    if x < 4:
        return 0.62 + 0.225 * math.sin(math.pi * x / 4) if x < 4 else 0
    if x < 6:
        return 0.62 - s / 2 * (x - 4)
    return 0.62 - s - 0.225 * math.sin(math.pi * (x - 6) / 4)


def bend(x, d=0.01):
    return (height(x - d) - 2 * height(x) + height(x + d)) / d**2


assert bend(2) < 0 and abs(bend(5)) < 1e-6 and bend(8) > 0 and abs(height(4 - 1e-6) - height(4)) < 1e-5 and abs(height(6 - 1e-9) - height(6)) < 1e-6


@figure("p7-09-curve-says-fill-or-empty", size=(FULL, 2.7), kind="graph",
        alt="A curve of the concentration along the liquid. First a hump, with an arrow down: it empties. Then a straight piece that falls, without an arrow: it stays. Then a hollow, "
            "with an arrow up: it fills.")
def fills(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 10), (0, 1), box=(1.0, 0.95, 12.7, 5.95))
    f.axes("", "", "", "", xticks=(), yticks=(), over=0.12)
    names(c, f, "place", "concentration", down=0.45, up=0.2)
    xs = [0.05 * k for k in range(201)]
    f.curve((xs, [height(x) for x in xs]), color="accent", width=2.5)
    c.arrow(f(2, height(2) - 0.03), f(2, height(2) - 0.26), color=CATION, width=1.8)
    c.arrow(f(8, height(8) + 0.03), f(8, height(8) + 0.26), color=GOOD, width=1.8)
    for x, y, words, col in ((2, 0.93, "hump: it empties", CATION), (6.05, 0.62, "straight: it stays", "ink"), (8, 0.42, "hollow: it fills", GOOD)):
        c.text(f(x, y), STRUT + words, color=col)
    c.text(f(9.95, 0.93), STRUT + "invented profile", pos="left", gap=0, color="mutedtext")
