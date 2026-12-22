"""P1, Chapter 6, fig:orb-string-modes. A string that is tied at both ends: one, two and three half waves fit, two and a
half do not."""

import math

from _p1_06 import SHADE
from _p1_06b import BROWN, TEAL

from chb.figlib import WIDE, figure

L, A = 5.2, 0.42


def string(c, x0, y, halves, colour):
    """The string at its two outer places and, thin, between them."""
    for k, w, dash in ((1.0, 1.5, None), (0.45, 0.5, None), (-0.45, 0.5, None), (-1.0, 1.0, "dashed")):
        pts = [(x0 + L * i / 120, y + A * k * math.sin(math.pi * halves * i / 120)) for i in range(121)]
        c.path(pts, color=colour if abs(k) == 1 else "muted", width=w, **({"dash": dash} if dash else {}))


@figure("p1-06-string-modes", size=(WIDE, 2.3), kind="drawing",
        alt="Four drawings of a string between two walls. With one half wave the string swings as one belly. With two half "
            "waves there is a point at rest in the middle, with three there are two such points. The fourth string has two "
            "and a half waves of this kind and arrives at the right wall in full swing, away from the place where it is "
            "tied. It is crossed out as impossible.")
def string_modes(c):
    for i, (j, words) in enumerate(((1, "1 half wave"), (2, "2 half waves"), (3, "3 half waves"), (2.5, "2½ half waves"))):
        y = -1.35 * i
        good = j != 2.5
        for x, s in ((0, -1), (L, 1)):
            c.polygon([(x, y - 0.5), (x + 0.16 * s, y - 0.5), (x + 0.16 * s, y + 0.5), (x, y + 0.5)], color=None, fill="#C9CED6")
            c.segment((x, y - 0.5), (x, y + 0.5), color="ink", width=0.8)
        string(c, 0, y, j, TEAL if good else BROWN)
        c.text((L + 0.4, y), words, pos="right", gap=2 if good else 2)
        if good:
            c.points([(L * k / j, y) for k in range(1, j)], color="ink", r=2.0)
            c.text((L + 0.4, y - 0.36), f"wavelength {'2L' if j == 1 else 'L' if j == 2 else '2L/3'}", pos="right", gap=2,
                   color=SHADE, size="footnotesize")
        else:
            c.points([(L, y)], color=BROWN, r=2.6)
            c.text((L + 0.4, y - 0.36), "misses the knot, does not last", pos="right", gap=2, color=BROWN, size="footnotesize")
