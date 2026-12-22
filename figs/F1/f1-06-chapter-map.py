"""F1, Chapter 6, fig:var-chapter-map. The four ideas of the chapter, each with a small picture and what to ask."""

import math

from _f1_06 import HOLD_P, HOLD_T, HOLD_V, SURF, TILE, Surface, line

from chb.figlib import FULL, figure, tint

WORDS = (("a cut", "one handle moves", "What is held?", "Which unit?", HOLD_V),
         ("a tile", "two steps, added", "Is the step", "small enough?", TILE),
         ("a way", "state or path", "Is it the same", "on every way?", HOLD_T),
         ("a flat place", "both slopes zero", "Is it a bowl", "or a pass?", HOLD_P))


def f(x, y):
    """A smooth surface with one slope up in x and one down in y."""
    return 1.3 + 0.9 * x - 1.6 * y + 0.7 * y * y


A = (0.45, 0.4)
SX, SY = 0.9, -1.6 + 1.4 * A[1]


def flat(x, y):
    return f(*A) + SX * (x - A[0]) + SY * (y - A[1])


assert abs((f(A[0], A[1] + 1e-6) - f(A[0], A[1] - 1e-6)) / 2e-6 - SY) < 1e-6 and flat(*A) == f(*A)


@figure("f1-06-chapter-map", size=(FULL, 2.4), kind="drawing",
        alt="Four small pictures. A cut through a surface: one handle moves; what is held, and which unit? A flat tile on the surface: two "
            "steps, added; is the step small enough? Two ways between two points of a map: state or path; is it the same on every way? "
            "Rings around a lowest point: both slopes zero; is it a bowl or a pass?")
def chapter_map(c):
    class Moved(Surface):
        shift = 0.0

        def at(self, x, y, z=None):
            q = super().at(x, y, z)
            return (float(q[0]) + self.shift, float(q[1]) + 3.4)

    for i, (head, way, first, second, color) in enumerate(WORDS):
        x0 = 5.4 * i
        if i < 2:
            s = Moved(c, f, (0, 1), (0, 1), (0, 2.3), size=(2.7, 2.7, 2.4))
            s.shift = 0.0
            s.shift = x0 - min(s.at(x, y, 0)[0] for x in (0, 1) for y in (0, 1))
            s.mesh(nx=6, ny=6, k=(0.92, 0.6))
        if i == 0:
            s.curve(line((0, 0.5), (1, 0.5)), color=HOLD_V, width=2.2)
            c.point(s.at(0.5, 0.5), r=2.4)
        elif i == 1:
            ring = [(A[0] + a, A[1] + b) for a, b in ((-0.3, -0.3), (0.3, -0.3), (0.3, 0.3), (-0.3, 0.3))]
            c.path([s.at(*q, flat(*q) + 0.02) for q in ring], closed=True, fill=tint(TILE, 0.45), color=TILE, width=1.4)
            c.point(s.at(*A), r=2.4)
        elif i == 2:
            a, b = (x0 + 0.3, 3.7), (x0 + 3.7, 6.4)
            c.arrow(a, (b[0], a[1]), color=HOLD_V, width=1.6)
            c.arrow((b[0], a[1]), b, color=HOLD_T, width=1.6)
            c.curve([(a[0] + 3.4 * (u - 0.26 * math.sin(math.pi * u)), a[1] + 2.7 * (u + 0.26 * math.sin(math.pi * u))) for u in (k / 40 for k in range(41))],
                    color=SURF, width=1.6)
            c.points([a, b], r=2.6)
        else:
            for r in (0.45, 0.95, 1.45):
                c.path([(x0 + 2.1 + 1.2 * r * math.cos(t) + 0.35 * r * math.sin(t), 5.0 + 1.05 * r * math.sin(t)) for t in (2 * math.pi * k / 60 for k in range(60))],
                       closed=True, color=HOLD_P, width=1.2)
            c.point((x0 + 2.1, 5.0), r=2.6)
        c.text((x0, 7.5), head, pos="right", gap=0)
        c.text((x0, 2.3), way, pos="right", gap=0, color=color)
        c.text((x0, 1.3), first, pos="right", gap=0)
        c.text((x0, 0.4), second, pos="right", gap=0)
