"""F7, Chapter 14, fig:flx-clock. How long five methods look, and how long five molecules stay in one shape, on one ruler."""

import math

from _f7_14 import IMPROPER, MIRROR, page, words

from chb.figlib import FULL, figure

METHODS = ((1 / (2.22 * 100 * 2.998e10), 1.75, ("infrared bands", "100 cm⁻¹ apart")), (1 / (2.22 * 3000), 5.0, ("fluorine lines", "3000 Hz apart")),
           (1e-3, 7.0, ("a camera",)), (1 / (2.22 * 100), 8.9, ("hydrogen lines", "100 Hz apart")), (3600, 11.7, ("separating", "two liquids")))
SHAPES = ((1 / 23.8e9, 1.15, ("ammonia",)), (4e-11, 3.55, ("phosphorus", "pentafluoride")), (3.6e-6, 6.3, ("cyclohexane",)), (1.6e10, 9.9, ("phosphane",)), (None, 12.3, ("water:", "never")))


@figure("f7-14-clock-of-the-methods", size=(FULL, 3.0), kind="drawing",
        alt="A ruler of times from ten to the minus fourteen seconds to ten to the twelve seconds. Above it five methods: infrared bands at one and a half times ten to the minus thirteen, fluorine lines at one and a half times ten to the minus four, a camera at a thousandth, hydrogen lines at four and a half thousandths, and a chemist who separates two liquids at about an hour. Below it five molecules: ammonia and phosphorus pentafluoride near four times ten to the minus eleven, cyclohexane near four millionths, phosphane at some hundreds of years, and water, which never changes.")
def clock(c):
    page(c, FULL, 3.0)
    x = lambda t: 0.55 + (math.log10(t) + 14) * 12.2 / 26  # noqa: E731
    y = 3.75
    c.arrow((0.4, y), (13.2, y), width=1.8)
    for e in range(-14, 13):
        c.segment((x(10.0 ** e), y - (0.14 if e % 4 else 0.22)), (x(10.0 ** e), y + (0.14 if e % 4 else 0.22)), width=0.9)
        if e % 4 == 0 and e < 12:
            c.label((x(10.0 ** e), y - 0.5), "1" if e == 0 else f"10^{{{e}}}", pos="center", size="small", color="mutedtext")
    for t, at, lines in METHODS:
        c.path([(x(t), y + 0.08), (x(t), y + 0.7), (at, y + 1.75)], color=IMPROPER, width=1.2)
        c.circle((x(t), y), 0.12, fill=IMPROPER, color="ink", width=0.7)
        words(c, (at, y + 2.0 + 0.225 * (len(lines) - 1)), lines, color=IMPROPER)
    for t, at, lines in SHAPES:
        if t:
            c.path([(x(t), y - 0.08), (x(t), y - 0.8), (at, y - 1.7)], color=MIRROR, width=1.2)
            c.circle((x(t), y), 0.12, fill=MIRROR, color="ink", width=0.7)
        else:
            c.arrow((12.6, y - 1.6), (13.05, y - 0.2), color=MIRROR, width=1.2)
        words(c, (at, y - 1.98 - 0.225 * (len(lines) - 1)), lines, color=MIRROR)
    c.text((0.3, 7.25), "how long a method needs", pos="right", gap=0, color=IMPROPER)
    c.text((0.3, 0.45), "how long a molecule stays in one shape", pos="right", gap=0, color=MIRROR)
    c.text((13.1, 0.45), "seconds", pos="left", gap=0, size="small", color="mutedtext")
    assert abs(METHODS[0][0] - 1.5e-13) < 2e-15 and abs(METHODS[1][0] - 1.5e-4) < 1e-6 and abs(SHAPES[0][0] - 4.2e-11) < 1e-13
