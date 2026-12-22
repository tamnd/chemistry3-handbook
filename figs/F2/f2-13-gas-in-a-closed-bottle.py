"""F2, Chapter 13, fig:was-gas-inside. A liquid that makes a gas, in an open beaker and in a closed vessel."""

from _f2_01 import HOT
from _f2_13 import ACID, STEEL, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"


def dots(c, n, x0, x1, y0, y1):
    for k in range(n):
        c.circle((x0 + (k + 0.5) / n * (x1 - x0), y0 + ((0.5 + 0.618034 * k) % 1) * (y1 - y0)), 0.07, fill=HOT, color=None)


@figure("f2-13-gas-in-a-closed-bottle", size=(FULL, 2.3), kind="particles",
        alt="Left: an open beaker with a liquid that makes a gas; the dots of the gas leave it and spread in the air. Middle: a closed plastic bottle with straight sides, the same "
            "liquid and a few dots above it. Right: the same bottle later, with many dots, bulging sides and a bulging bottom. Under it stands: do not touch, leave, tell the person in charge.")
def gas(c):
    c.view(0, 13.4, 0.45, 5.6)
    c.segment((0.1, 1.6), (13.3, 1.6), width=1.0)
    c.polygon([(0.9, 1.65), (2.9, 1.65), (2.9, 2.6), (0.9, 2.6)], fill=tint(ACID, 0.75), color=None)
    c.path([(0.9, 3.9), (0.9, 1.63), (2.9, 1.63), (2.9, 3.9)], width=1.2)
    dots(c, 18, 0.5, 3.4, 2.85, 5.45)
    words(c, 1.9, 1.2, ["open: the gas", "goes away"], step=0.42)
    for x, swell, n in ((6.3, 0.0, 6), (10.9, 0.34, 34)):
        body = [(x - 1.0, 1.63), (x - 1.0 - swell, 2.4), (x - 1.0 - swell, 3.4), (x - 0.95, 4.2), (x - 0.4, 4.6), (x - 0.4, 4.85), (x + 0.4, 4.85), (x + 0.4, 4.6), (x + 0.95, 4.2),
                (x + 1.0 + swell, 3.4), (x + 1.0 + swell, 2.4), (x + 1.0, 1.63)]
        c.polygon([(x - 1.0, 1.65), (x + 1.0, 1.65), (x + 1.0 + swell, 2.4), (x + 1.0 + swell, 2.6), (x - 1.0 - swell, 2.6), (x - 1.0 - swell, 2.4)], fill=tint(ACID, 0.75), color=None)
        c.path(body, closed=True, width=1.4 if swell else 1.2, color=HOT if swell else "ink")
        c.rounded_rect(x - 0.52, 4.8, x + 0.52, 5.15, 0.05, fill=STEEL, color=None)
        dots(c, n, x - 0.8 - swell, x + 0.8 + swell, 2.75, 3.75)
    words(c, 6.3, 1.2, ["closed: the gas", "stays inside"], step=0.42)
    words(c, 10.9, 1.2, ["swollen: do not touch it,", "leave, tell the person in charge"], step=0.42, color=HOT)
    c.arrow((7.9, 3.1), (8.9, 3.1), width=1.3)
