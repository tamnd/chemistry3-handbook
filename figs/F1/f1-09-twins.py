"""F1, Chapter 9, fig:eig-twins. The pendulums and the orbitals around one matrix, mode by mode."""

import math

from _f1_09 import KEEP, OTHER, matrix

from chb.figlib import FULL, figure


def pair(c, x, y, signs, colour):
    """Two pendulums, out by the signs."""
    c.path([(x - 0.95, y + 0.75), (x + 0.95, y + 0.75)], color="muted", width=1.0)
    for u, s in zip((-0.5, 0.5), signs, strict=True):
        q = (x + u + s * 1.35 * math.sin(0.25), y + 0.75 - 1.35 * math.cos(0.25))
        c.path([(x + u, y + 0.75), q], color="ink", width=0.8)
        c.circle(q, 0.14, color=colour, fill=colour)


def waves(c, x, y, signs, colour):
    """Two orbitals as two bumps, and their sum."""
    c.path([(x - 1.6, y), (x + 1.6, y)], color="muted", width=0.7)
    f = [(-1.6 + 0.04 * i) for i in range(81)]
    c.path([(x + u, y + 0.62 * sum(s * math.exp(-1.7 * abs(u - p)) for s, p in zip(signs, (-0.6, 0.6), strict=True))) for u in f], color=colour, width=1.8)
    for p in (-0.6, 0.6):
        c.circle((x + p, y), 0.07, color="ink", fill="ink")


@figure("f1-09-twins", size=(FULL, 2.6), kind="drawing",
        alt="In the middle the matrix with the rows a, minus b and minus b, a. Left: two pendulums side by side with the eigenvalue a minus b, "
            "and two against each other with a plus b. Right: two waves that add up between two nuclei, with the energy a minus b, "
            "and two that cancel in the middle, with a plus b.")
def twins(c):
    matrix(c, (0, 0), [["a", "−b"], ["−b", "a"]], ("ink", "ink"), dx=0.9, dy=0.8)
    for y, signs, k, v, w in ((1.45, (-1, 1), OTHER, "(1, −1)", "a + b"), (-1.45, (1, 1), KEEP, "(1, 1)", "a − b")):
        pair(c, -4.6, y, signs, k)
        waves(c, 4.9, y, [1, -1] if signs[0] < 0 else [1, 1], k)
        c.text((0, y + 0.18 * (1 if y > 0 else -1)), v, pos="center", gap=0, color=k)
        c.text((-2.5, y), w, pos="center", gap=0, color=k)
        c.text((2.4, y), w, pos="center", gap=0, color=k)
    c.text((-3.7, 2.75), "square of a frequency", pos="center", gap=0)
    c.text((3.9, 2.75), "energy", pos="center", gap=0)
    c.view(-6.4, 6.9, -2.3, 3.05)
