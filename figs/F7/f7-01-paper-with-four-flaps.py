"""F7, Chapter 1, fig:kal-flaps. A square of paper with four flaps in space, and its improper turn seen from the top."""

import math

from _f7 import IMPROPER, MIRROR, TURN, _spot, mark, page
from _f7_01 import DARK, PAPER, SHADE, cross, flat, hook

from chb.figlib import FULL, figure

WIDTH, HIGH = 0.62, 0.62                                                       # a flap reaches from 1 - WIDTH to 1 on its side


def flaps():
    """The feet and the direction, +1 up and -1 down, of the four flaps. A side is seen from outside, so its right end is its first end
    when one goes round against the clock from the top."""
    out = []
    for k in range(4):
        a = math.radians(90 * k)
        turned = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in ((1, -1 + 2), (1, 1 - WIDTH))]
        out.append((turned, 1 if k % 2 == 0 else -1))
    return out


@figure("f7-01-paper-with-four-flaps", size=(FULL, 2.2), kind="drawing",
        alt="Left, a square of paper in space with a narrow flap at the right end of each side, two folded up and two folded down. Right, three small views from the top. A filled strip is a flap that points up, an open one points down. After a quarter turn each strip has the wrong kind, with a red cross. After the mirror in the paper all are right, with a green hook.")
def paper(c):
    page(c, FULL, 2.2)
    v = (27, 27, 1.22, (2.6, 3.0))
    space = lambda p, h=0.0: _spot((p[0], h, -p[1]), *v)
    sheet = [space(p)[0] for p in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    parts = []
    for (p, q), up in flaps():
        pts = [space(p), space(q), space(q, up * HIGH), space(p, up * HIGH)]
        middle = space(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2))[1]
        back = middle < 0
        parts.append((0 if back and up < 0 else 2 if back else 3, [a for a, _ in pts], back and up < 0))
    parts.append((1, sheet, False))
    for _, pts, hidden in sorted(parts, key=lambda t: t[0]):
        c.path(pts, closed=True, color=DARK, fill=PAPER if pts is sheet else SHADE, width=1.1, opacity=None)
    for _, pts, hidden in parts:
        if hidden:
            c.path(pts, closed=True, color=DARK, width=0.7, dash="dashed")
    c.text((2.6, 0.4), "two up, two down")
    for k in range(3):
        at, r = (6.5 + 2.65 * k, 3.1), 0.72
        c.path(flat([(-1, -1), (1, -1), (1, 1), (-1, 1)], at, r), closed=True, color=DARK, fill=PAPER, width=1.0)
        for j, ((p, q), up) in enumerate(flaps()):
            kind = up * (-1 if k == 2 else 1)
            out = [(p[0] * 1.0, p[1]), q]
            a = math.radians(90 * j)
            far = (0.24 * math.cos(a), 0.24 * math.sin(a))
            strip = [*out, (q[0] + far[0], q[1] + far[1]), (p[0] + far[0], p[1] + far[1])]
            c.path(flat(strip, at, r, 90 if k else 0), closed=True, color=DARK, fill=DARK if kind > 0 else "white", width=1.0)
            if j == 0:
                c.circle(flat([(0.78, 0.69)], at, r, 90 if k else 0)[0], 0.07, fill=IMPROPER, color=None)
        mark(c, at, 4, 0.18, improper=True)
        c.text((at[0], 1.4), ("start", "quarter turn", "then mirror")[k], color=("ink", TURN, MIRROR)[k])
        if k:
            (cross if k == 1 else hook)(c, (at[0], 0.75))
            c.arrow((at[0] - 1.6, 3.1), (at[0] - 1.02, 3.1), color=IMPROPER, width=1.4)
