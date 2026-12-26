"""B3, Chapter 2, fig:dhm-three-views. Melting for the eye, as a molecule and on paper. The curve is that of the twenty pairs in 0.05 mol/L of salt; an open helix takes up 1.37 times the light of a closed one, as in Volume B1."""

import math

from _b3 import DNA, GREY, WRONG, page, tint
from _b3_01 import glass, panel, plot, wave, words
from _b3_02 import SOFT, TWENTY, melts, opened
from chb.figlib import FULL, figure


def molecule(c, x, y, wide, open_, turns=3.0, high=0.24):
    """A helix whose places in open_ (as parts of its length) are parted. An open end parts for good, an open middle is a loop."""
    n = 120
    def gap(u):
        for a, b in open_:
            if a <= u <= b:
                if a == 0:
                    return 0.5 * min(1, (b - u) / 0.12)
                if b == 1:
                    return 0.5 * min(1, (u - a) / 0.12)
                return 0.42 * math.sin(math.pi * (u - a) / (b - a)) ** 0.7
        return 0
    for k in range(int(8 * turns)):
        u = (k + 0.5) / (8 * turns)
        if gap(u) == 0:
            a = 2 * math.pi * turns * u
            c.segment((x + wide * u, y + high * math.sin(a)), (x + wide * u, y + high * math.sin(a + 2.3)), color=tint(DNA, 0.55), width=1.0)
    for shift, ink, s in ((0, DNA, 1), (2.3, SOFT, -1)):
        pts = []
        for k in range(n + 1):
            u, g = k / n, gap(k / n)
            pts.append((x + wide * u, y + high * math.sin(2 * math.pi * turns * u + shift) * (1 - min(1, g / 0.25)) + s * g))
        c.path(pts, color=ink, width=1.8)


@figure("b3-02-three-views-melting", size=(FULL, 2.95), aspect="auto", kind="three-views",
        alt="Three panels. For the eye: a cold and a hot glass, both clear. The molecules: a closed helix, one with open ends and a loop in the middle, and two single strands. On paper: the light taken up rises in an S from 1.00 at 45 degrees to 1.37 at 70 degrees, with the middle at 57 degrees.")
def three_views(c):
    page(c, FULL, 2.95)
    for a, b, title in ((0.1, 3.5, "for the eye"), (3.7, 8.0, "the molecules"), (8.2, 13.35, "on paper")):
        panel(c, a, 0.15, b, 7.35, GREY, 0.97)
        words(c, (a + b) / 2, 6.95, title)
    for y, t in ((4.35, "cold"), (1.3, "hot")):
        glass(c, 1.8, y, 1.7, 2.0)
        words(c, 1.8, y - 0.35, t)
    words(c, 1.8, 0.5, "both are clear", colour="mutedtext")
    molecule(c, 4.1, 5.85, 3.5, [])
    molecule(c, 4.1, 3.8, 3.5, [(0, 0.2), (0.45, 0.66), (0.86, 1)])
    c.path(wave(4.1, 1.85, 3.5, 0.13, 1.6), color=DNA, width=1.8)
    c.path(wave(4.1, 1.1, 3.5, 0.13, 1.9, 2.0), color=SOFT, width=1.8)
    for y in (5.0, 2.65):
        c.arrow((5.85, y + 0.15), (5.85, y - 0.25), color=GREY, width=1.0)
    tm = melts(*TWENTY, 0.05)
    at = plot(c, 9.35, 1.55, 3.65, 4.2, (45, 70), (1.0, 1.4), [50, 60, 70], [1.0, 1.1, 1.2, 1.3, 1.4], "", "", ywords=["1.0", "1.1", "1.2", "1.3", "1.4"])
    c.path([at(45 + k / 4, 1 + 0.37 * opened(45 + k / 4, TWENTY[0], tm)) for k in range(101)], color=DNA, width=2.2)
    c.circle(at(tm, 1.185), 0.1, fill="white", color=WRONG, width=1.6)
    words(c, 8.4, 6.2, "light taken up at 260 nm", "right")
    words(c, 13.1, 0.62, "temperature, °C", "left")
