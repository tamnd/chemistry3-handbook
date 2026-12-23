"""S14, Chapter 4, fig:shr-pairs-on-the-line. Cl2 counted three times: around the left atom, around the right atom, all of it."""

import math

from _s14_04 import CL2, MARK, draw, page, words
from chb.figlib import FILL, FULL, figure, tint

assert CL2.around(0) == CL2.around(1) == 8 and CL2.drawn == CL2.brought == 14


def loop(c, x0, x1, y, r):
    """A line around the dots between x0 and x1."""
    right = [(x1 + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))) for t in range(-90, 91, 6)]
    left = [(x0 + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))) for t in range(90, 271, 6)]
    c.path(right + left, closed=True, color=MARK, width=1.1, dash="dashed", fill=tint(MARK, 0.86), layer=FILL)


@figure("s14-04-pairs-on-the-line", size=(FULL, 1.45), kind="drawing",
        alt="Three drawings of Cl2 with dots. In the first a line goes around the left atom, its three lone pairs and the shared pair: 8. "
            "In the second it goes around the right atom with the same shared pair: 8. In the third it goes around everything: 14.")
def three_counts(c):
    page(c, FULL, 1.45)
    for k, (a, b, n, t) in enumerate(((0, 0.42, "8", "around the left atom"), (1.01, 1.43, "8", "around the right atom"), (0, 1.43, "14", "in the molecule"))):
        x, y = 1.45 + 4.55 * k, 2.45
        loop(c, x + a, x + b, y, 0.62)
        draw(c, CL2, (x, y), bond=1.3, shared="dots")
        words(c, (x + 0.715, 1.25), r"\textbf{" + n + "}", size="large")
        words(c, (x + 0.715, 0.6), t, size="footnotesize")
