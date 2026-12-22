"""P1, Chapter 13, fig:gas-size-and-pull. Two reasons why a real gas leaves the law: the room taken, and the pull back."""

import math

from _p1_13 import AIR, MARK, PUSH, tint

from chb.figlib import FULL, figure

BALL = 0.55
CROWD = [(1.45, 1.35), (4.2, 1.75), (2.3, 3.7)]
GUEST = (CROWD[0][0] + 2 * BALL * math.cos(0.5), CROWD[0][1] + 2 * BALL * math.sin(0.5))      # it touches the first ball
BEHIND = [(2.45, 4.15), (1.5, 2.55), (2.75, 0.95)]
FRONT = (4.75, 2.6)
WIDE, HIGH = 5.8, 5.0
for i, p in enumerate(CROWD):
    assert 2 * BALL < min(p[0], WIDE - p[0], p[1], HIGH - p[1]) and all(math.dist(p, q) > 4 * BALL for q in CROWD[:i])


@figure("p1-13-size-and-pull", size=(FULL, 2.4), panels=2, kind="particles",
        alt="Two boxes with a few large balls. Left: round each ball lies a pale ring where the centre of one more ball "
            "cannot be, so less room is left. Right: a ball on its way to the right wall is pulled back by the balls "
            "behind it, with small arrows. In front of it there is none.")
def size_and_pull(a, b):
    for p in CROWD:
        a.circle(p, 2 * BALL, color=None, fill=tint(PUSH, 0.72))
    for p in CROWD:
        a.circle(p, BALL, color=AIR, fill=tint(AIR, 0.45), width=0.9)
    a.circle(GUEST, BALL, color="ink", fill=None, width=0.9, dash="dashed")
    a.point(GUEST, r=1.8)
    a.text((WIDE / 2, -0.75), "the balls take room")
    for p in BEHIND:
        d = math.dist(p, FRONT)
        u = ((p[0] - FRONT[0]) / d, (p[1] - FRONT[1]) / d)
        s, e = 0.62, min(0.62 + 3.4 / d, d - 0.6)
        b.arrow((FRONT[0] + s * u[0], FRONT[1] + s * u[1]), (FRONT[0] + e * u[0], FRONT[1] + e * u[1]), color=PUSH, width=1.1)
    for p in (*BEHIND, FRONT):
        b.circle(p, BALL, color=AIR, fill=tint(AIR, 0.45), width=0.9)
    b.text((WIDE / 2, -0.75), "the balls pull each other")
    b.arrow((WIDE + 1.6, FRONT[1] + 1.2), (WIDE + 0.12, FRONT[1] + 0.35), color=MARK, width=1.0)
    b.text((WIDE + 1.65, FRONT[1] + 1.55), "a softer hit", color=MARK)
    for c in (a, b):
        c.polygon([(0, 0), (WIDE, 0), (WIDE, HIGH), (0, HIGH)], fill=None, width=1.3)
    a.view(-0.2, WIDE + 0.2, -1.1, HIGH + 0.2)
    b.view(-0.2, WIDE + 3.0, -1.1, HIGH + 0.2)
