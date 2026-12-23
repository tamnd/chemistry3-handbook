"""S14, Chapter 5, fig:une-turn-in-a-field. Polar molecules between two plates without a charge, and with a charge."""

import math

import numpy as np
from _s14_05 import MINUS, PLUS, ball, page, sign_at, stick, words
from chb.figlib import FULL, figure, tint


def molecule(c, x, y, turn):
    """HCl with the direction of its plus end, H, in degrees."""
    u = np.array([math.cos(math.radians(turn)), math.sin(math.radians(turn))])
    p, q = np.array([x, y]) - 0.13 * u, np.array([x, y]) + 0.3 * u
    stick(c, p, q)
    ball(c, q, "H", 0.16, "none")
    ball(c, p, "Cl", 0.25, "none")


def plate(c, x, sign, y0=1.1, y1=5.5):
    ink = {"+": PLUS, "-": MINUS, "": "#6B7280"}[sign]
    c.path([(x - 0.14, y0), (x + 0.14, y0), (x + 0.14, y1), (x - 0.14, y1)], closed=True, fill=tint(ink, 0.6), color="ink", width=0.9)
    if sign:
        for y in np.linspace(y0 + 0.4, y1 - 0.4, 6):
            sign_at(c, (x, y), sign, s=0.09)


@figure("s14-05-turn-in-a-field", size=(FULL, 2.35), kind="particles",
        alt="Two boxes between two plates, with twelve molecules of one large green and one small white ball. Left, the plates have no charge, and the molecules point in "
            "all directions. Right, the left plate is plus and the right plate is minus, and the white balls, the plus ends, look to the minus plate.")
def field(c):
    page(c, FULL, 2.35)
    g = np.random.default_rng(11)
    for x0, on in ((0.75, False), (7.35, True)):
        plate(c, x0, "+" if on else "")
        plate(c, x0 + 5.3, "-" if on else "")
        for i in range(4):
            for j in range(3):
                x, y = x0 + 0.95 + 1.13 * i + g.uniform(-0.1, 0.1), 1.8 + 1.45 * j + g.uniform(-0.12, 0.12)
                molecule(c, x, y, g.uniform(-38, 38) if on else (57 + 137.5 * (4 * j + i)) % 360)
        words(c, (x0 + 2.65, 0.5), "with charge" if on else "without charge", size="footnotesize")
