"""F7, Chapter 12, fig:brk-lab. A half straw with its two marks, and the model with all small balls outside and with two pushed in."""

import math

from _f7_12 import DARK, SIX, TURN, bond, page, paint, spot3, square

from chb.figlib import FULL, figure

NUMBER = (1, 6, 2, 5, 4, 3)                                # for z, -z, x, -x, y, -y: 1 up, 2 toward you, 4 right


@figure("f7-12-lab-soft-octahedron", size=(FULL, 3.5), kind="drawing",
        alt="Above, a half straw of 8 centimeters with marks at 3.75 and at 5.75 centimeters from its left end; the first centimeter goes into the ball of clay, and the number 1 stands at the right end. Below, two models with six half straws in a ball of clay. In the left one all six small balls are near the outer ends. In the right one the balls 1 and 6 are nearer to the middle.")
def lab(c):
    page(c, FULL, 3.5)
    x0, y = 1.6, 7.35
    square(c, (x0, y - 0.22), (x0 + 1.0, y + 0.22), color=DARK, fill="#D6A77A", width=0.9)
    square(c, (x0 + 1.0, y - 0.22), (x0 + 8.0, y + 0.22), color=DARK, fill="#FDF6E3", width=0.9)
    for d in (3.75, 5.75):
        c.segment((x0 + d, y - 0.22), (x0 + d, y + 0.22), color=TURN, width=2.0)
        c.segment((x0 + d, y - 0.3), (x0 + d, y - 0.75), color="muted", width=0.7)
        c.text((x0 + d, y - 1.0), f"{d} cm", size="small", color=TURN)
    c.text((x0 + 7.6, y), "1", size="small")
    c.segment((x0, y + 0.3), (x0, y + 0.75), color="muted", width=0.7)
    c.segment((x0 + 8, y + 0.3), (x0 + 8, y + 0.75), color="muted", width=0.7)
    c.arrow((x0, y + 0.6), (x0 + 8, y + 0.6), color="muted", width=0.9, both=True)
    c.text((x0 + 8.3, y + 0.6), "8 cm", pos="right", gap=0, size="small")
    c.text((x0 + 0.5, y - 1.0), "in the ball", size="small", color="mutedtext")
    for x, inside in ((3.4, ()), (10.0, (0, 1))):
        v = (28, 18, 0.31, (x, 2.95))
        parts = []
        for k, p in enumerate(SIX):
            end = tuple(8.25 * a for a in p)
            parts += bond(c, v, (0, 0, 0), end, color="#D6B26A", width=3.4)
            place = tuple((4.0 if k in inside else 6.0) * a for a in p)
            q, z = spot3(place, v)
            parts.append((z + 0.3, lambda q=q, k=k, inside=inside: c.circle(q, 0.24, fill="#86EFAC" if k in inside else "#F3C97A", color=DARK, width=1.0)))
            w = spot3(tuple((14 if k == 3 else 9.5) * a for a in p), v)[0]
            parts.append((99, lambda w=w, k=k: c.text(w, str(NUMBER[k]), size="small")))
        q, z = spot3((0, 0, 0), v)
        parts.append((z + 1.5, lambda q=q: c.circle(q, 0.39, fill="#C08457", color="#7C4A21", width=1.0)))
        paint(parts)
    assert abs(math.hypot(6, 6) - 8.49) < 0.01 and abs(math.hypot(6, 4) - 7.21) < 0.01
