"""The film z = a (x² - y²) on a round ring. For a small bend this is the minimal surface to a good measure; the test below looks
at the mean curvature in the middle, which is zero, and at its largest value on the net."""

import math

from _p8 import ATTRACT, EDGE, GREY, METAL, REPEL, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"
A = 0.32
AZ, EL = math.radians(32), math.radians(28)


def height(x, y):
    return A * (x * x - y * y)


def mean(x, y):
    """Mean curvature of the net at (x, y)."""
    p, q = 2 * A * x, -2 * A * y
    return ((1 + q * q) * 2 * A - (1 + p * p) * 2 * A) / (2 * (1 + p * p + q * q) ** 1.5)


assert mean(0, 0) == 0 and max(abs(mean(math.cos(t / 9), math.sin(t / 9))) for t in range(57)) < 0.12


def look(x, y, z):
    a, b = x * math.cos(AZ) - y * math.sin(AZ), x * math.sin(AZ) + y * math.cos(AZ)
    return a, z * math.cos(EL) + b * math.sin(EL), b


@figure("p8-02-saddle-with-no-pressure", size=(FULL, 2.9), kind="drawing",
        alt="A film like a saddle on a bent round wire. Through the middle go two lines at a right angle: an orange one that bends "
            "up at both ends, and a blue one that bends down at both ends. On the right: one over r plus one over minus r is zero.")
def saddle(c):
    page(c, FULL, 2.9)
    s, x0, y0 = 3.35, 4.1, 3.55
    q = lambda x, y: (x0 + s * look(x, y, height(x, y))[0], y0 + s * look(x, y, height(x, y))[1])  # noqa: E731
    cells = []
    nr, na = 9, 48
    for i in range(nr):
        for k in range(na):
            corner = [(r * math.cos(t), r * math.sin(t)) for r, t in ((i / nr, 2 * math.pi * k / na), ((i + 1) / nr, 2 * math.pi * k / na),
                                                                     ((i + 1) / nr, 2 * math.pi * (k + 1) / na), (i / nr, 2 * math.pi * (k + 1) / na))]
            mx, my = sum(p[0] for p in corner) / 4, sum(p[1] for p in corner) / 4
            n = (-2 * A * mx, 2 * A * my, 1.0)
            light = (n[0] * -0.5 + n[1] * -0.35 + n[2] * 0.8) / math.sqrt(sum(v * v for v in n))
            cells.append((look(mx, my, height(mx, my))[2], corner, light))
    for _, corner, light in sorted(cells, key=lambda t: -t[0]):
        c.path([q(*p) for p in corner], closed=True, color=tint(WATER, 0.62), width=0.3, fill=tint(WATER, max(0.35, min(0.95, 0.15 + 0.8 * light))), layer=BACK)
    c.path([q(math.cos(math.radians(3 * k)), math.sin(math.radians(3 * k))) for k in range(121)], color=METAL, width=3.2)
    foot = q(0, -1)
    c.path([foot, (foot[0] + 0.12, 0.35)], color=METAL, width=3.2)
    for ink, line in ((REPEL, [(-0.97 + 1.94 * k / 40, 0) for k in range(41)]), (ATTRACT, [(0, -0.97 + 1.94 * k / 40) for k in range(41)])):
        c.path([q(*p) for p in line], color=ink, width=2.2, layer=MARK)
    c.circle(q(0, 0), 0.09, color=EDGE, fill="ink", width=0.5, layer=MARK + 1)
    c.segment((8.6, 5.7), (9.3, 5.7), color=REPEL, width=2.2)
    c.text((9.4, 5.7), STRUT + "bends up: radius $r$", pos="right", gap=3)
    c.segment((8.6, 4.9), (9.3, 4.9), color=ATTRACT, width=2.2)
    c.text((9.4, 4.9), STRUT + "bends down: radius $-r$", pos="right", gap=3)
    c.text((8.6, 3.5), r"$\dfrac1r+\dfrac1{-r} = 0$", pos="right", gap=0)
    c.text((8.6, 2.2), STRUT + "the same air on both sides", pos="right", gap=0, color=GREY)
