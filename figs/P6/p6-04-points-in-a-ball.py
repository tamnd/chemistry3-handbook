"""P6, Chapter 4, fig:mon-ball. The points of a cube with a distance of at most 6, the still picture of the moving figure."""

from _p6_04 import FULL, GREY, MANY, MARK, SMALL, WAY, card, cos, count_ball, page, pi, sin, sqrt, tint, words

from chb.figlib import figure

TURN, TILT = pi * 38 / 180, pi * 24 / 180


def place(p, scale=0.83):
    """The place of a point of the room on the paper, and how near it is."""
    x, y, z = p
    across = -x * sin(TURN) + y * cos(TURN)
    out = x * cos(TURN) + y * sin(TURN)
    return 4.35 + scale * across, 2.12 + scale * (z * cos(TILT) - out * sin(TILT)), out * cos(TILT) + z * sin(TILT)


@figure("p6-04-points-in-a-ball", size=(FULL, 3.1), kind="drawing",
        alt="Three axes from a corner. Around the corner lies a crowd of points on a grid in the room, and a curved "
            "surface with the radius 6 ends it: an eighth of a ball. Beside it: 78 points, the volume of the part "
            "is 113.1.")
def f(c):
    page(c, FULL, 3.1)
    r = 6
    pts = [(i, j, k) for i in range(1, r) for j in range(1, r) for k in range(1, r) if i * i + j * j + k * k <= r * r]
    volume = pi / 6 * r**3
    assert len(pts) == count_ball(r) == 78 and round(volume, 1) == 113.1
    for a, s in (((7.3, 0, 0), "$j_x$"), ((0, 7.3, 0), "$j_y$"), ((0, 0, 6.8), "$j_z$")):
        x, y, _ = place(a)
        c.arrow(place((0, 0, 0))[:2], (x, y), width=1.0, color=GREY)
        words(c, x + (0.35 if a[1] else -0.3 if a[0] else 0.35), y + (0.1 if a[2] else -0.1), s)
    for f_ in (lambda t: (cos(t), sin(t), 0), lambda t: (cos(t), 0, sin(t)), lambda t: (0, cos(t), sin(t))):
        c.path([place([r * v for v in f_(pi * i / 120)])[:2] for i in range(61)], color=MANY, width=1.5)
    for b in (0.25, 0.5, 0.75):
        z = r * b
        q = sqrt(r * r - z * z)
        c.path([place((q * cos(pi * i / 120), q * sin(pi * i / 120), z))[:2] for i in range(61)], color=MANY, width=0.5)
    deep = [place(p)[2] for p in pts]
    for p in sorted(pts, key=lambda p: place(p)[2]):
        x, y, d = place(p)
        near = (d - min(deep)) / (max(deep) - min(deep))
        c.circle((x, y), 0.075 + 0.05 * near, color=WAY, width=0.4, fill=tint(WAY, 0.75 * (1 - near)), layer=MARK)
    card(c, 9.3, 4.6, 13.1, 5.4, "78 points", color=WAY)
    card(c, 9.3, 2.9, 13.1, 4.1, ["an eighth of a ball:", "volume 113.1"], color=MANY)
    words(c, 11.2, 2.2, "Near points are dark.", size=SMALL, color=GREY)
