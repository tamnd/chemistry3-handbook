"""P7, Chapter 3, fig:com-pull-and-heat. Only the pull, both, only the heat: three waters round one plus ion."""

import math

from _p7 import STRUT, WATER, ion, page, tint

from chb.figlib import BACK, FULL, figure

BOTH = ((-1, 0.62, 0.45), (-1, -0.72, 0.62), (-1, -0.35, -0.98), (-1, 1.32, -0.62), (-1, -1.42, -0.35), (-1, 0.55, 1.4), (-1, 1.45, 1.3),
        (1, 1.4, 0.35), (1, -1.25, 1.35), (1, 0.62, -1.42), (1, -1.35, -1.3))
FREE = ((-1, 0.95, 0.25), (-1, -1.4, 1.2), (-1, -0.3, -1.35), (-1, 1.4, -1.25), (-1, -1.45, -0.55), (-1, 0.15, 1.45),
        (1, -0.62, 0.45), (1, 1.3, 1.3), (1, 0.6, -0.75), (1, -0.85, -1.05), (1, -0.65, 1.35))
assert sum(s for s, _, _ in BOTH) + 1 == -2 and sum(1 for s, x, y in BOTH if s < 0 and math.hypot(x, y) < 1.1) == 3


@figure("p7-03-pull-and-heat", size=(FULL, 2.2), kind="particles",
        alt="Three squares of water with a plus ion in the middle. Left, only the pull: plus and minus ions sit side by side like in a crystal. "
            "Middle, both: ions everywhere, with a few more minus ions near the middle. Right, only the heat: plus and minus ions are mixed "
            "without any order, also near the middle.")
def three(c):
    page(c, FULL, 2.2)
    side, y = 3.7, 2.95
    for x, title, below in ((2.1, "only the pull", "a crystal"), (6.73, "both", "a few more minus near the ion"),
                            (11.36, "only the heat", "no order")):
        c.path([(x - side / 2, y - side / 2), (x + side / 2, y - side / 2), (x + side / 2, y + side / 2), (x - side / 2, y + side / 2)],
               closed=True, width=0.7, color="muted", fill=tint(WATER, 0.9), layer=BACK)
        c.text((x, 5.2), STRUT + title)
        c.text((x, 0.6), STRUT + below)
    for i in range(-2, 3):
        for j in range(-2, 3):
            if abs(i) + abs(j) < 4:
                ion(c, 2.1 + 0.44 * i, y + 0.44 * j, 1 if (i + j) % 2 == 0 else -1, 0.2)
    for x, places in ((6.73, BOTH), (11.36, FREE)):
        ion(c, x, y, 1, 0.25)
        for s, dx, dy in places:
            ion(c, x + dx, y + dy, s, 0.17, light=True)
