"""P1, Chapter 8, fig:pul-onion-shells. The push of a thin shell of charge, from outside and from inside."""

import math

from _p1_08 import CLOUD, PUSH, electron

from chb.figlib import FULL, figure

R = 1.75                               # radius of the shell in the drawing
A = R / 3                              # the place of the electron inside: 1 to the near side, 2 to the far side
NEAR, FAR = R - A, R + A
assert abs(FAR / NEAR - 2) < 1e-9
assert abs((FAR / NEAR) ** 2 * (NEAR / FAR) ** 2 - 1) < 1e-9      # four times the charge, a quarter of the push


def arc(c, x, a, b, **kw):
    c.path([(x + R * math.cos(math.radians(a + (b - a) * k / 40)), R * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)], **kw)


def hit(px, angle):
    """The point where a ray from (px, 0) meets the shell around (0, 0)."""
    dx, dy = math.cos(angle), math.sin(angle)
    t = -px * dx + math.sqrt(R * R - (px * dy) ** 2)
    return px + t * dx, t * dy


@figure("p1-08-onion-shells", size=(FULL, 2.7), kind="drawing",
        alt="Two thin shells of negative charge, seen in section. Left: the electron is outside the shell, and one long arrow "
            "pushes it away from the centre. Right: the electron is inside the shell, twice as far from the left side as from "
            "the right side. A narrow double cone cuts a small piece from the near side and a piece twice as wide from the far "
            "side. The two arrows on the electron are equal and point against each other.")
def onion(c):
    # outside
    x = 0.0
    c.circle((x, 0), R, color=CLOUD, width=3.0)
    c.point((x, 0), color="ink", r=1.6)
    c.path([(x, 0), (x + 2.45, 0)], color="muted", width=0.6, dash="dashed")
    electron(c, x + 2.6, 0, r=0.17)
    c.arrow((x + 2.85, 0), (x + 4.35, 0), color=PUSH, width=2.0)
    c.text((x + 3.6, 0.1), "push", pos="above", color=PUSH, gap=3)
    c.text((x, 0.1), "centre", pos="above", size="footnotesize", gap=2)
    c.text((x + 0.9, -R - 0.35), "The shell is nearer than you.", pos="below", gap=0)
    # inside
    x = 8.2
    c.circle((x, 0), R, color=CLOUD, width=3.0)
    half = math.radians(13)
    for sign in (1, -1):
        c.path([(x + A, 0), (x + hit(A, sign * half)[0], hit(A, sign * half)[1])], color="muted", width=0.6)
        c.path([(x + A, 0), (x + hit(A, math.pi + sign * half)[0], hit(A, math.pi + sign * half)[1])], color="muted", width=0.6)
    near = math.degrees(math.atan2(hit(A, half)[1], hit(A, half)[0]))
    far = math.degrees(math.atan2(hit(A, math.pi - half)[1], hit(A, math.pi - half)[0]))
    assert 1.7 < (180 - far) / near < 2.3
    arc(c, x, -near, near, color=PUSH, width=4.2)
    arc(c, x, far, 360 - far, color=PUSH, width=4.2)
    electron(c, x + A, 0, r=0.17)
    c.arrow((x + A, 0.62), (x + A - 0.8, 0.62), color=PUSH, width=1.8)
    c.arrow((x + A, -0.62), (x + A + 0.8, -0.62), color=PUSH, width=1.8)
    c.text((x + R + 0.12, 0), "near and small", pos="right", size="footnotesize", gap=2)
    c.text((x - R - 0.12, 0.45), "twice as far,", pos="left", size="footnotesize", gap=2)
    c.text((x - R - 0.12, 0.02), "four times", pos="left", size="footnotesize", gap=2)
    c.text((x - R - 0.12, -0.41), "the charge", pos="left", size="footnotesize", gap=2)
    c.text((x, -R - 0.35), "The shell is farther out than you.", pos="below", gap=0)
