"""M2, Chapter 13: the net of the lab, the wrong cube, the figures of the problems and the summary."""

import itertools
import math

from _m2_13 import *  # noqa: F403
from _m2_13 import AMBER, FULL, GREY, LARGE, NIGHT, ONE, PALE, RED, SMALL, W, WRONG, Solid, big, even, floor, lines, moment, np, oxide, page, panels, shade, side, small, tint, turned, words
from chb.figlib import figure
from chb.figlib import physics as pl


def net(c, at, k, lean, n=3, tape=False, hole=None, mark=True):
    """n x n squares on their tips, in units of the straight distance of two middles. Gives the middles of the squares."""
    step = k * math.cos(math.radians(lean))
    at = np.asarray(at, float)
    mid = {(i, j): at + step * np.array([i - (n - 1) / 2, j - (n - 1) / 2]) for i in range(n) for j in range(n)}
    if hole:
        p = (mid[0, 0] + mid[1, 1]) / 2
        r = 0.5 * k
        a = math.radians(lean)
        u, v = r * (math.cos(a) - math.sin(a)), r * (math.cos(a) + math.sin(a))
        c.polygon([p + (0, u), p + (v, 0), p - (0, u), p - (v, 0)], fill=hole, color="none", width=0)
    for (i, j), p in mid.items():
        t = turned(lean if (i + j) % 2 == 0 else -lean)
        c.polygon([p + 0.5 * k * np.array(v) @ t for v in ((1, 0), (0, 1), (-1, 0), (0, -1))], fill=tint(LARGE, 0.62), color=LARGE, width=1.1)
        if mark:
            c.circle(p, 0.055 * k, color=NIGHT, width=0.9, fill="white")
    if tape:
        for (i, j), p in mid.items():
            for d in ((1, 0), (0, 1)):
                q = mid.get((i + d[0], j + d[1]))
                if q is not None:
                    t = turned(lean if (i + j) % 2 == 0 else -lean)
                    e = p + 0.5 * k * np.array(d) @ t
                    v = (q - p) / np.linalg.norm(q - p)
                    s = np.array((-v[1], v[0]))
                    g, h = 0.1 * k, 0.032 * k
                    c.polygon([e + g * v + h * s, e + g * v - h * s, e - g * v - h * s, e - g * v + h * s], fill="#FDE68A", color="#A16207", width=0.5)
    return mid


@figure("m2-13-lab-paper-squares", size=(FULL, 3.1), kind="drawing",
        alt="Two nets of nine paper squares that stand on their tips and are joined with tape at the corners. Left: straight, with a square hole and equal diagonals p and q. Right: leaned by 12 degrees, the hole is a rhombus with a short diagonal p and a long diagonal q. Below each net the distance w from the middle of the first to the middle of the third square.")
def lab(c):
    page(c, FULL, 3.1)
    x = panels(c, even(2), 0.1, 7.15, ("straight", "leaned by 12 degrees"))
    for m, a in zip(x, (0, 12), strict=True):
        k = 1.95
        mid = net(c, (m, 3.95), k, a, tape=True)
        p = (mid[0, 0] + mid[1, 1]) / 2
        r = 0.5 * k
        t = math.radians(a)
        u, v = r * (math.cos(t) - math.sin(t)), r * (math.cos(t) + math.sin(t))
        c.arrow(p - (0, u), p + (0, u), both=True, color=WRONG, width=1.2)
        c.arrow(p - (v, 0), p + (v, 0), both=True, color=ONE, width=1.2)
        words(c, p[0] + 0.17, p[1] + 0.38 * u / r + 0.02, "$p$", WRONG)
        words(c, p[0] - 0.42, p[1] - 0.17, "$q$", ONE)
        y = 0.55
        for s in ((0, 0), (2, 0)):
            c.segment(mid[s], (mid[s][0], y), color=GREY, width=0.6, dash="dotted")
        c.arrow((mid[0, 0][0], y), (mid[2, 0][0], y), both=True, color=NIGHT, width=1.0)
        words(c, m, y + 0.22, "$w$")


@figure("m2-13-error-cube-is-normal", size=(FULL, 2.8), kind="drawing",
        alt="Left, under a cross: the cube of the books with large ions at the corners, oxide ions in the faces and a small ion in the middle. Right, under a hook: a hundred small squares, and only nine of them are coloured as cubes.")
def wrong_cube(c):
    page(c, FULL, 2.8)
    x = panels(c, even(2), 0.75, 6.35, ("in the books", "in a hundred crystals"))
    s = Solid(c, (x[0], 3.5), 3.0, 20, 16)
    s.box(width=0.8)
    for p in itertools.product((0, 1), repeat=3):
        big(s, p, 0.14)
    for p in itertools.product((0, 0.5, 1), repeat=3):
        if sorted(p).count(0.5) == 2:
            oxide(s, p, 0.09)
    small(s, (0.5, 0.5, 0.5), 0.075)
    s.paint()
    d = 0.5
    for i, j in itertools.product(range(10), repeat=2):
        p = (x[1] + (i - 4.5) * d, 3.55 + (j - 4.5) * d)
        on = j == 9 and i < 9
        c.rounded_rect(p[0] - 0.19, p[1] - 0.19, p[0] + 0.19, p[1] + 0.19, 0.03, fill=WRONG if on else tint(LARGE, 0.72), color=NIGHT, width=0.5)
    words(c, x[0], 0.35, "always a cube?")
    words(c, x[1], 0.35, "a cube: fewer than ten", WRONG)


@figure("m2-13-problem-leaned-net", size=(FULL, 2.6), kind="structure",
        alt="Four squares that hold each other at the corners, with a hole between them. Left: straight, the hole is a square with the side s. Right: the squares are turned by the angle theta, their neighbours the other way, and the hole is a narrow rhombus with the same side s.")
def leaned(c):
    page(c, FULL, 2.6)
    x = panels(c, even(2), 0.1, 5.9, ("straight", "leaned"))
    for m, a in zip(x, (0, 16), strict=True):
        k = 2.5
        mid = net(c, (m, 3.0), k, a, n=2, hole=tint(AMBER, 0.3), mark=False)
        p = mid[0, 0]
        t = turned(a)
        tip = [p + 0.5 * k * np.array(v) @ t for v in ((-1, 0), (0, -1))]
        n = p - (tip[0] + tip[1]) / 2
        q = (tip[0] + tip[1]) / 2 - n / np.linalg.norm(n) * 0.22
        words(c, q[0], q[1], "$s$")
        if a:
            c.segment(p, p + (0.5 * k, 0), color=GREY, width=0.9, dash="dashed")
            c.segment(p, p + 0.5 * k * np.array((1, 0)) @ t, color=NIGHT, width=1.0)
            c.path([p + 0.75 * np.array((math.cos(b), math.sin(b))) for b in np.linspace(0, math.radians(a), 12)], color=NIGHT, width=0.9)
            words(c, p[0] + 0.45, p[1] + 0.33, r"$\theta$")
        for v in mid.values():
            c.point(v, color=NIGHT, r=2.4)


@figure("m2-13-problem-three-frames", size=(FULL, 2.35), kind="structure",
        alt="Three frames of nine octahedra from the side. 1: the small ball is in the middle of each. 2: in each octahedron it has moved up. 3: it has moved up in the first column, down in the second and up in the third.")
def three(c):
    page(c, FULL, 2.35)
    x = panels(c, even(3), 0.1, 5.15, ("1", "2", "3"))
    for f, m in enumerate(x):
        k = 1.3
        for i, j in itertools.product(range(3), range(3)):
            p = np.array((m + (i - 1) * k, 2.62 + (j - 1) * k))
            tip = [p + 0.5 * k * np.array(v) for v in ((1, 0), (0, 1), (-1, 0), (0, -1))]
            c.polygon(tip, fill=tint(LARGE, 0.68), color=LARGE, width=1.0)
            for q in tip:
                c.circle(q, 0.085, fill=RED, color=shade(RED, -0.45), width=0.5)
        for i, j in itertools.product(range(3), range(3)):
            p = np.array((m + (i - 1) * k, 2.62 + (j - 1) * k))
            d = 0 if f == 0 else 1 if f == 1 or i % 2 == 0 else -1
            if d:
                c.arrow(p - (0, 0.33 * d), p + (0, 0.4 * d), color=WRONG, width=1.3)
            c.circle(p + (0, 0.1 * d), 0.1, fill=PALE, color=NIGHT, width=0.9)


@figure("m2-13-problem-spinel-moments", size=(3.9, 2.8), kind="graph",
        alt="A graph with the part x of zinc from 0 to 0.5 to the right and the moment of a kilogram upwards. The line of the rule rises from 96 to 165. The four measured dots are below it: 76.4 at 0, 97.1 at 0.1, 120.1 at 0.3 and 110.1 at 0.5.")
def zinc(c):
    page(c, 3.9, 2.8)
    f = pl.Frame(c, (0, 0.54), (60, 175), box=(1.2, 1.1, 9.5, 6.4))
    f.axes(x="", y="", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[60, 80, 100, 120, 140, 160])

    def rule(x):
        return (4 + 6 * x) * 9.274e-24 * 6.02214076e23 / ((231.53 + 9.54 * x) / 1000)
    assert [round(rule(x), 1) for x in (0, 0.1, 0.3, 0.5)] == [96.5, 110.5, 138.2, 165.4]
    c.path([f(x, rule(x)) for x in np.linspace(0, 0.5, 40)], color=ONE, width=2.0)
    for x, y in ((0, 76.4), (0.1, 97.1), (0.3, 120.1), (0.5, 110.1)):
        c.point(f(x, y), color=WRONG, r=4)
    words(c, f(0.24, 0)[0], f(0, 150)[1], "two groups", ONE)
    words(c, f(0.4, 0)[0], f(0, 106)[1], "measured", WRONG)
    words(c, 5.35, 0.28, r"part $x$ of zinc")
    words(c, 0.1, 6.75, r"A m$^2$/kg", pos="right")


@figure("m2-13-summary-two-families", size=(FULL, 3.55), kind="drawing",
        alt="Five panels. Above: nine octahedra from above with ions that fit; nine leaned octahedra with smaller ions; one octahedron with the small ion shifted up. Below: a small place with four oxide ions beside a large place with six; and two groups of arrows, five short ones down and nine up, with four left.")
def summary(c):
    page(c, FULL, 3.55)
    x = panels(c, even(3), 4.9, 8.4, ("the guest fits", "too small: the frame leans", "too large: B can shift"))
    floor(c, (x[0], 6.65), 1.08, 0, 3, a_ion=0.26)
    floor(c, (x[1], 6.65), 1.08, 13, 3, a_ion=0.17)
    side(c, (x[2], 6.65), 0.98, 0, 0.32)
    x = panels(c, even(2), 0.1, 4.15, ("two kinds of places", "two groups of arrows"))
    s = Solid(c, (x[0] - 1.45, 2.0), 1.35, 28, 16, middle=(0, 0, 0))
    te = [np.array(v) * 0.72 for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
    s.body(te, SMALL, opacity=0.45)
    s.disc((0, 0, 0), SMALL, 0.16, up=-0.1)
    for p in te:
        oxide(s, p, 0.17, up=0.1)
    s.paint()
    s = Solid(c, (x[0] + 1.45, 2.0), 1.3, 24, 14, middle=(0, 0, 0))
    s.octa((0, 0, 0), 1.0, LARGE, opacity=0.45)
    s.disc((0, 0, 0), LARGE, 0.2, up=-0.1)
    for p in ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)):
        oxide(s, p, 0.17, up=0.1)
    s.paint()
    for n, a, up, col in ((5, x[1] - 1.75, False, SMALL), (9, x[1] + 1.15, True, LARGE)):
        for j in range(n):
            moment(c, a + (j - (n - 1) / 2) * 0.36, 2.35, 1.9, up, col, 2.0)
        words(c, a, 0.75, f"{n} {'up' if up else 'down'}", col)


_ = lines
