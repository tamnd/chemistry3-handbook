"""P3, Chapter 10, fig:mix-check-reference. Four substances with empty places for the reference state and the activity."""

from _p3 import page
from _p3_10 import FIRST, SECOND, ball, lines, tint

from chb.figlib import WIDE, figure

H = 2.6


@figure("p3-10-check-reference", size=(WIDE, H), kind="particles",
        alt="Four small pictures: water in a thin solution, oxygen dissolved in water, nitrogen in the air, a crystal of sugar. Under each stand two empty boxes, for the "
            "state from which you count and for the activity.")
def check_reference(c):
    page(c, WIDE, H)
    words = (("water in thin", "sugar water"), ("oxygen in", "this water"), ("nitrogen", "in air"), ("a crystal", "of sugar"))
    for k, w in enumerate(words):
        x0 = 1.75 + 2.27 * k
        c.rounded_rect(x0, 3.4, x0 + 2.0, 5.2, 0.08, width=0.7, color="ink", fill=tint(SECOND, 0.88) if k < 2 else None)
        if k < 2:
            for j in range(4):
                for i in range(5):
                    ball(c, (x0 + 0.24 + 0.38 * i, 3.68 + 0.41 * j), FIRST if (i, j) == (3, 1) else SECOND, 0.15)
        elif k == 2:
            for i, p in enumerate(((0.3, 0.4), (1.0, 0.3), (1.7, 0.5), (0.5, 1.0), (1.2, 1.0), (0.3, 1.5), (1.65, 1.4), (1.05, 1.55), (1.75, 0.95))):
                ball(c, (x0 + p[0], 3.4 + p[1]), FIRST if i in (1, 5) else SECOND, 0.12)
        else:
            for j in range(4):
                for i in range(5 - (j == 3)):
                    ball(c, (x0 + 0.32 + 0.34 * i, 3.72 + 0.34 * j), FIRST, 0.16)
        lines(c, (x0 + 1.0, 5.85), w)
        for y in (2.3, 1.0):
            c.rounded_rect(x0, y - 0.4, x0 + 2.0, y + 0.5, 0.05, width=0.7, color="muted", dash="dashed")
    lines(c, (0.85, 2.35), ("count", "from"))
    c.text((0.85, 1.05), "$a$")
