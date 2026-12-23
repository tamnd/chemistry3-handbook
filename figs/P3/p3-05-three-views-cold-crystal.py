"""P3, Chapter 5, fig:low-three-views. The cold crystal as you see it, as its molecules do it, and in symbols."""

import math
import random

from _p3_05 import ENTROPY, MATTER, STRUT, S, thimble, tint

from chb.figlib import FULL, figure, particles


def molecule(c, x, y, r, ghost=False):
    """A flat molecule with a ring, seen a little from the side: only a sign for it."""
    p = [(-0.75, 0.0), (-0.4, 0.34), (0.3, 0.34), (0.65, 0.0), (0.3, -0.34), (-0.4, -0.34)]
    c.path([(x + r * u, y + r * v) for u, v in p], closed=True, fill=None if ghost else tint(MATTER, 0.55), color="muted" if ghost else "ink", width=0.6 if ghost else 0.9)
    if not ghost:
        c.segment((x + 0.65 * r, y), (x + 1.05 * r, y), color="ink", width=1.6)


@figure("p3-05-three-views-cold-crystal", size=(FULL, 2.7), kind="three-views", panels=3,
        alt="Three views. What you see: a thimble full of white powder. What the particles do: rows of equal molecules, each in its place, with only a trace of motion. What "
            "the symbols say: the entropy is 167.59 at 298 K, 1.40 at 13 K, and goes to zero.")
def views(a, b, s):
    particles.three_views(a, b, s, height=11.5)
    thimble(a, 5.0, 1.5, 3.4, wires=1.2)
    a.text((5.0, 0.7), STRUT + "the same white powder", color="mutedtext", size="footnotesize")
    rng = random.Random(3)
    for j in range(5):
        for i in range(4):
            x, y = 1.5 + 2.3 * i + 0.35 * (j % 2), 2.3 + 1.85 * j
            t = rng.uniform(0, 6.3)
            molecule(b, x + 0.09 * math.cos(t), y + 0.09 * math.sin(t), 0.95, ghost=True)
            molecule(b, x, y, 0.95)
    b.text((5.0, 0.7), STRUT + "each hardly moves", color="mutedtext", size="footnotesize")
    assert (round(S(298.16), 2), round(S(13.0), 2)) == (167.59, 1.4), (S(298.16), S(13.0))
    for y, t in ((9.4, r"$S(298\ \mathrm{K}) = 167.59$"), (7.0, r"$S(13\ \mathrm{K}) = 1.40$")):
        s.text((5.0, y), t, color=ENTROPY)
    s.text((5.0, 8.2), STRUT + "J/(mol K)", color="mutedtext", size="footnotesize")
    s.text((5.0, 5.8), STRUT + "J/(mol K)", color="mutedtext", size="footnotesize")
    s.rounded_rect(0.8, 2.2, 9.2, 4.5, 0.3, color=ENTROPY, width=1.0, fill=tint(ENTROPY, 0.92))
    s.text((5.0, 3.35), r"$S \to 0$ \strut for $T \to 0$", color=ENTROPY)
