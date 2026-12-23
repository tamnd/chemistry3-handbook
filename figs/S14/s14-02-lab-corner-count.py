"""S14, Chapter 2, fig:giv-lab-corner-count. A ruler across the picture of the crystals, and the test of a corner with paper."""

import math

from _s14_02 import MARK, STRUT, page

from chb.figlib import figure

# middle, half width, half height, turn in degrees, and whether the ruler touches it
CRYSTALS = ((0.9, 4.15, 0.36, 0.36, 12, 0), (2.0, 3.35, 0.4, 0.4, 28, 0), (3.2, 4.2, 0.34, 0.34, -8, 0), (4.5, 3.75, 0.42, 0.42, 40, 0), (5.7, 4.3, 0.33, 0.33, 5, 0),
            (0.85, 2.67, 0.36, 0.36, -15, 1), (2.9, 2.62, 0.33, 0.33, 0, 1), (3.95, 2.7, 0.4, 0.36, 20, 1), (5.35, 2.66, 0.36, 0.36, -32, 1))


def crystal(c, x, y, a, b, turn, touched):
    t = math.radians(turn)

    def at(u, v):
        return x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)

    c.polygon([at(a, b), at(-a, b), at(-a, -b), at(a, -b)], fill="white" if touched else "#D5D9DE", color=MARK if touched else "muted", width=1.8 if touched else 0.8)
    if a > 0.3:
        c.polygon([at(0.5 * a, 0.5 * b), at(-0.5 * a, 0.5 * b), at(-0.5 * a, -0.5 * b), at(0.5 * a, -0.5 * b)], color="muted", width=0.5)


@figure("s14-02-lab-corner-count", size=(4.75, 2.05), kind="apparatus",
        alt="Left: square crystals on a dark ground with a ruler across the picture. Four crystals touch the ruler, and they have a number. Right: the corner of a sheet of paper lies on the corner of a crystal. On the first one it fits, and the second one sticks out on the left.")
def lab_corner_count(c):
    page(c, 4.75, 2.05)
    c.polygon([(0.15, 0.85), (6.5, 0.85), (6.5, 4.95), (0.15, 4.95)], fill="#4B5563", color="ink", width=1.0)
    for q in CRYSTALS:
        crystal(c, *q)
    c.polygon([(0.15, 1.35), (6.5, 1.35), (6.5, 2.3), (0.15, 2.3)], fill="#F1E3B5", color="ink", width=1.0)
    for k in range(32):
        x = 0.25 + 0.2 * k
        c.segment((x, 2.3), (x, 2.3 - (0.3 if k % 5 == 0 else 0.16)), color="ink", width=0.6)
    for k, q in enumerate(q for q in CRYSTALS if q[-1]):
        c.text((q[0], 1.68), str(k + 1), color=MARK)
    c.text((3.3, 0.4), STRUT + "take those that touch")
    for x, lean, words in ((7.3, 0.0, "it fits"), (10.0, 0.55, "it does not")):
        y = 1.6
        shape = [(x, y), (x + 1.3, y), (x + 1.3 - lean, y + 1.4), (x - lean, y + 1.4)]
        c.polygon(shape, fill="#C3C9D1", color="ink", width=1.4)
        # the corner of the paper lies on the corner of the crystal, and its lower edge runs along the lower side
        c.polygon([(x, y), (x + 1.9, y), (x + 1.9, y + 2.6), (x, y + 2.6)], fill="#FFF9E5", color="#B45309", width=1.6)
        c.path(shape, closed=True, color="muted", width=0.8, dash="dashed")
        c.text((x + 0.95, y + 2.05), STRUT + "paper", color="#B45309", size="footnotesize")
        c.text((x + 0.8, 1.15), STRUT + words, color=MARK if lean == 0 else "#B45309", size="footnotesize")

    c.text((9.5, 0.4), STRUT + "test the corner")
