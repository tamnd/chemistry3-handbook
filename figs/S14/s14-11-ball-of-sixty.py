"""S14, Chapter 11, fig:gia-ball-of-sixty. The molecule C60 with its rings of five filled."""

import numpy as np
from _s14_11 import LONE, MARK, STRUT, View, ball60, near, page, paint, rings, step

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s14-11-ball-of-sixty", size=(FULL, 2.4), kind="molecule-3d",
        alt="A ball of balls and lines, seen from the front, with its back half very pale. Its lines form rings of five, which are filled, and rings of six. Each ring of five has only rings of six around it. "
            "It is 0.7 nm wide from nucleus to nucleus. Beside it stand a filled ring of five and an empty ring of six with their names.")
def ball_of_sixty(c):
    page(c, FULL, 2.4)
    p = ball60()
    b = near(p, 1.4)
    assert len(b) == 90 and round(2 * np.linalg.norm(p[0]) / 10, 2) in (0.69, 0.70, 0.71)
    v = View(4.0, 3.35, 0.72, az=14, el=-22)
    fives = [f for f in rings(b, 5) if sum(v.depth(p[i]) for i in f) > 0.6]
    paint(c, v, p, b, r=0.14, faces=[(f, "#F0B95B") for f in fives], most=0.88, depth=(-1.0, 3.2))
    ph.dimension(c, (4.0 - 3.52 * 0.72, 0.62), (4.0 + 3.52 * 0.72, 0.62), None)
    c.text((4.0, 0.3), STRUT + "0.7 nm")
    for y, n, words, tone in ((3.95, 5, "a ring of five", "#F0B95B"), (1.95, 6, "a ring of six", None)):
        q = [step((8.4, y), 90 + 360 * k / n, 0.62) for k in range(n)]
        c.polygon(q, fill=tone, color="#4B5563", width=1.8)
        for a in q:
            c.circle(a, 0.12, n=36, fill="#30363D", color="white", width=0.5)
        c.text((9.5, y), STRUT + words, pos="right", color=LONE if n == 5 else MARK)
