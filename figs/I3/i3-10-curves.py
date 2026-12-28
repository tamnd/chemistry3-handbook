"""I3, Chapter 10: curves and lines. fig:hyg-opening, fig:hyg-slide, fig:hyg-straight, fig:hyg-phosphines, fig:hyg-alkenes, fig:hyg-check-order,
fig:hyg-choice, fig:hyg-answer-side. The curves are computed from the equations of the chapter. The points of the two lines of real numbers have their source there."""

import math

from _i3 import GIFT, METAL, OTHER, PHOSPHINE, SHORE, ce, page, panel, say
from chb.figlib import FULL, figure, tint

RT = 8.314462618e-3 * 298.15


def speed(p):
    """The speed as a part of its largest value, for free phosphine in multiples of K."""
    return 1 / (1 + p)


def frame(c, X, Y, x, y, xs=(), ys=(), xname="", yname="", grid=True, form=str, size="normalsize"):
    """Two axes with their marks. x and y are the ranges."""
    c.arrow((X(x[0]), Y(y[0])), (X(x[1]) + 0.25, Y(y[0])), color="ink", width=1.0)
    c.arrow((X(x[0]), Y(y[0])), (X(x[0]), Y(y[1]) + 0.25), color="ink", width=1.0)
    for v in xs:
        c.segment((X(v), Y(y[0])), (X(v), Y(y[0]) - 0.08), color="ink", width=0.9)
        say(c, X(v), Y(y[0]) - 0.32, form(v), size=size)
    for v in ys:
        if grid:
            c.segment((X(x[0]), Y(v)), (X(x[1]), Y(v)), color="light", width=0.6)
        say(c, X(x[0]) - 0.14, Y(v), form(v), pos="left", size=size)
    if xname:
        say(c, X(x[1]) + 0.25, Y(y[0]) - 0.78, xname, pos="left")
    if yname:
        say(c, X(x[0]) - 0.1, Y(y[1]) + 0.55, yname, pos="right")


def line(c, X, Y, f, a, b, hue, n=120, width=2.2, dash="solid"):
    c.path([(X(u), Y(f(u))) for u in (a + (b - a) * k / n for k in range(n + 1))], color=hue, width=width, dash=dash)


def dot(c, x, y, hue, r=0.1, fill=None):
    c.circle((x, y), r, fill=fill or hue, color=hue, width=1.6)


@figure("i3-10-opening-curve-goes-down", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="A computed curve. The speed of a hydrogenation falls when phosphine is added: from 100 percent to 50 percent when the phosphine is K, and to 9 percent at ten times "
            "K. A dashed line that rises shows what the chemist hoped.")
def opening(c):
    page(c, FULL, 2.55)
    X, Y = lambda p: 1.6 + 1.08 * p, lambda s: 1.35 + 0.0335 * s
    frame(c, X, Y, (0, 10), (0, 120), (0, 2, 4, 6, 8, 10), (0, 50, 100), "free phosphine, in multiples of $K$", r"speed in \%")
    line(c, X, Y, lambda p: 100 + 9 * p, 0, 2.6, SHORE, dash="dashed", width=1.6)
    say(c, X(2.75), Y(122), "the hope", pos="right", color="mutedtext")
    line(c, X, Y, lambda p: 100 * speed(p), 0, 10, OTHER)
    say(c, X(2.3), Y(43), "what happens (computed)", pos="right", color=OTHER)
    dot(c, X(1), Y(50), OTHER)


@figure("i3-10-more-phosphine-less-speed", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="On the left the computed curve of the speed against free phosphine, with a point at four times K and 20 percent of the speed. On the right two bars: 80 percent of "
            "the metal waits and 20 percent works.")
def slide(c):
    page(c, FULL, 2.6)
    X, Y = lambda p: 1.4 + 0.33 * p, lambda s: 1.35 + 0.042 * s
    frame(c, X, Y, (0, 20), (0, 100), (0, 5, 10, 15, 20), (0, 50, 100), "free phosphine, in multiples of $K$", r"speed in \%, computed")
    line(c, X, Y, lambda p: 100 * speed(p), 0, 20, OTHER)
    p = 4
    works = 100 * speed(p)
    assert abs(works - 20) < 1e-9
    c.segment((X(p), Y(0)), (X(p), Y(works)), color=SHORE, width=1.0, dash="dashed")
    dot(c, X(p), Y(works), OTHER, 0.13)
    for x, share, name, hue in ((9.7, 100 - works, "waits", PHOSPHINE), (11.9, works, "works", GIFT)):
        c.rounded_rect(x - 0.6, Y(0), x + 0.6, Y(100), 0.04, color=SHORE, width=0.8, fill="white")
        c.rounded_rect(x - 0.6, Y(0), x + 0.6, Y(share), 0.04, color=hue, width=1.2, fill=tint(hue, 0.6))
        say(c, x, Y(0) - 0.32, name)
        say(c, x, Y(share) + (-0.3 if share > 50 else 0.3), rf"{share:.0f} \%")
    say(c, 10.8, Y(100) + 0.55, "share of the metal")


SMALL = ((0.5, 1.03), (1, 0.97), (2, 1.02), (3, 0.98), (4.5, 1.03), (6, 0.985))      # amount in multiples of K, and the factor of its error, chosen


@figure("i3-10-straight-in-another-way", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Two computed graphs. On the left the speed falls with free phosphine in a curve. On the right one divided by the speed rises in a straight line. The line goes on "
            "to the left of zero and meets the axis at minus K.")
def straight(c):
    page(c, FULL, 2.55)
    X, Y = lambda p: 1.15 + 0.68 * p, lambda s: 1.35 + 3.9 * s
    frame(c, X, Y, (0, 6.6), (0, 1.0), (0, 2, 4, 6), (0, 0.5, 1), "phosphine$/K$", "speed")
    line(c, X, Y, speed, 0, 6.5, OTHER)
    U, V = lambda p: 8.3 + 0.68 * p, lambda s: 1.35 + 0.52 * s
    c.arrow((U(-1.4), V(0)), (U(6.6) + 0.25, V(0)), color="ink", width=1.0)
    c.arrow((U(0), V(0)), (U(0), V(7.5) + 0.25), color="ink", width=1.0)
    for v in (0, 2, 4, 6):
        c.segment((U(v), V(0)), (U(v), V(0) - 0.08), color="ink", width=0.9)
        say(c, U(v), V(0) - 0.32, str(v))
    say(c, U(6.6) + 0.25, V(0) - 0.78, "phosphine$/K$", pos="left")
    say(c, U(0) - 0.1, V(7.5) + 0.55, "1/speed", pos="right")
    for v in (2, 4, 6):
        c.segment((U(0), V(v)), (U(6.6), V(v)), color="light", width=0.6)
        say(c, U(0) - 0.14, V(v), str(v), pos="left")
    line(c, U, V, lambda p: 1 + p, 0, 6.4, OTHER)
    line(c, U, V, lambda p: 1 + p, -1, 0, OTHER, dash="dashed")
    dot(c, U(-1), V(0), OTHER, fill="white")
    say(c, U(-1), V(0) - 0.32, "$-K$", color=OTHER)
    for p, e in SMALL:
        dot(c, X(p), Y(speed(p) * e), METAL, 0.09)
        dot(c, U(p), V((1 + p) / e), METAL, 0.09)


FOUR = (("Cl", 0.23, 1.8), ("H", 0.0, 41), ("CH3", -0.17, 86), ("OCH3", -0.27, 100))


def best(points):
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return my - slope * mx, slope


@figure("i3-10-line-of-the-phosphines", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The logarithm of the relative speed against the constant sigma of the group on the phosphine. Chlorine 0.23 and 0.26, hydrogen 0 and 1.61, CH3 minus 0.17 and 1.93, "
            "OCH3 minus 0.27 and 2.00. The best line falls with the slope minus 3.5.")
def phosphines(c):
    page(c, FULL, 2.6)
    X, Y = lambda s: 6.9 + 17.5 * s, lambda v: 1.4 + 1.85 * v
    points = [(s, math.log10(v)) for _, s, v in FOUR]
    a, b = best(points)
    assert abs(a - 1.266) < 0.001 and abs(b + 3.52) < 0.005
    frame(c, X, Y, (-0.32, 0.3), (0, 2.3), (-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3), (0, 1, 2), r"$\sigma$ of the group", "logarithm of the relative speed",
          form=lambda v: f"${v:g}$")
    line(c, X, Y, lambda s: a + b * s, -0.29, 0.27, OTHER, width=1.8)
    for (name, *_), (s, v), (dx, dy) in zip(FOUR, points, ((-0.35, -0.3), (0.35, 0.25), (0.25, 0.32), (-0.05, -0.4)), strict=True):
        dot(c, X(s), Y(v), GIFT)
        say(c, X(s) + dx, Y(v) + dy, ce(name), color=GIFT)
    say(c, X(0.1), Y(a + b * 0.1) + 0.35, "slope $-3.5$", pos="right", color=OTHER)
    say(c, X(-0.3), Y(0.35), "pushes electrons", pos="right", color="mutedtext")
    say(c, X(0.3), Y(1.85), "pulls electrons", pos="left", color="mutedtext")


ALKENES = (("cyclohexene", 32), ("one R", 30), ("two R at one end", 27), ("two R, \\emph{cis}", 10), ("two R, \\emph{trans}", 2), ("ring with three groups", 0.6))


def alkene(c, x, y, kind, s=0.34):
    """A double bond with its groups as lines."""
    a, b = (x - s / 2, y), (x + s / 2, y)
    arm = lambda p, dx, dy: (p[0] + 0.85 * s * dx, p[1] + 0.85 * s * dy)
    hue = METAL
    if kind in (0, 5):
        pts = [(x + s * math.cos(math.radians(60 * k)), y + s * math.sin(math.radians(60 * k))) for k in range(6)]
        c.path(pts, color=hue, width=1.6, closed=True)
        q = [(x + 0.76 * (u - x), y + 0.76 * (v - y)) for u, v in pts[1:3]]
        c.segment(*q, color=hue, width=1.6)
        if kind == 5:
            c.segment(pts[1], (pts[1][0] + 0.3 * s, pts[1][1] + 0.55 * s), color=OTHER, width=1.6)
        return
    for d in (-0.05, 0.05):
        c.segment((a[0], a[1] + d), (b[0], b[1] + d), color=hue, width=1.6)
    ends = {1: ((b, 0.8, 0.8),), 2: ((b, 0.8, 0.8), (b, 0.8, -0.8)), 3: ((a, -0.8, 0.8), (b, 0.8, 0.8)), 4: ((a, -0.8, -0.8), (b, 0.8, 0.8))}[kind]
    for p, dx, dy in ends:
        q = arm(p, dx, dy)
        c.segment(p, q, color=OTHER, width=1.6)


@figure("i3-10-alkenes-in-order", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Six alkenes on a ladder of factors of ten. Rate constants: cyclohexene 32, one group R 30, two R at one end 27, two R cis 10, two R trans 2, a ring with three "
            "groups 0.6.")
def alkenes(c):
    page(c, FULL, 2.5)
    X = lambda v: 5.9 + 2.85 * (math.log10(v) + 0.45)
    for v in (1, 10, 100):
        c.segment((X(v), 0.75), (X(v), 6.05), color="light", width=0.8)
        say(c, X(v), 0.42, str(v), color="mutedtext")
    for k, (name, v) in enumerate(ALKENES):
        y = 5.65 - 0.92 * k
        alkene(c, 0.7, y, k)
        say(c, 1.45, y, name, pos="right")
        c.segment((X(10**-0.45), y), (X(v), y), color=GIFT, width=1.4)
        dot(c, X(v), y, GIFT, 0.12)
        say(c, X(v) + 0.28, y, f"{v:g}", pos="right")


@figure("i3-10-check-order-of-minus-one", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three graphs of the speed for 1, 2 and 4 parts. Left the speeds are 1, 2 and 4. In the middle they are 1, 0.5 and 0.25. Right they are 1, 1 and 1.")
def order(c):
    page(c, FULL, 2.3)
    for k, (f, words) in enumerate(((lambda n: n, "1, 2, 4"), (lambda n: 1 / n, "1, 0.5, 0.25"), (lambda n: 1, "1, 1, 1"))):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.36, 5.74, "ABC"[k])
        X, Y = lambda n, x=x: x + 0.75 + 0.75 * n, lambda v: 1.55 + 0.72 * v
        c.arrow((X(0), Y(0)), (X(4.4), Y(0)), color="ink", width=1.0)
        c.arrow((X(0), Y(0)), (X(0), Y(4.6)), color="ink", width=1.0)
        for n in (1, 2, 4):
            say(c, X(n), Y(0) - 0.32, str(n))
        for v in (1, 2, 4):
            say(c, X(0) - 0.12, Y(v), str(v), pos="left")
        line(c, X, Y, f, 0.0 if k != 1 else 0.24, 4.2, OTHER, width=1.8)
        for n in (1, 2, 4):
            dot(c, X(n), Y(f(n)), OTHER, 0.1)
        say(c, x + 2.18, 0.5, "speeds " + words, size="small", color="mutedtext")


@figure("i3-10-small-difference-large-choice", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The share of one hand in percent against the difference of the two passes in kJ per mol at 25 degrees Celsius. It is 50 at 0, 77 at 3, 91 at 5.7 and 99 at 11.4.")
def choice(c):
    page(c, FULL, 2.6)
    X, Y = lambda d: 1.6 + 0.72 * d, lambda s: 1.35 + 0.084 * (s - 50)
    f = lambda d: 100 / (1 + math.exp(-d / RT))
    frame(c, X, Y, (0, 15), (50, 100), (0, 3, 6, 9, 12, 15), (50, 60, 70, 80, 90, 100), "difference of the passes in kJ/mol", r"share of one hand in \%, computed")
    line(c, X, Y, f, 0, 15, OTHER)
    for d, words, dx, dy in ((RT * math.log(54 / 46), "1968: 54 to 46", 0.3, -0.02), (RT * math.log(10), "10 to 1", 0.15, -0.38), (RT * math.log(99), "99 to 1", 0.0, -0.4)):
        dot(c, X(d), Y(f(d)), GIFT)
        say(c, X(d) + dx, Y(f(d)) + dy, words, pos="right", color=GIFT)
    assert abs(RT * math.log(99) - 11.4) < 0.05 and abs(f(3) - 77) < 0.5


@figure("i3-10-answer-side-road", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The computed speed against rhodium, both on ladders of factors of ten. On the left the curve follows a dashed line with slope one, on the right a dashed line with slope "
            "one half.")
def side_road(c):
    page(c, FULL, 2.7)
    X, Y = lambda t: 5.4 + 1.95 * t, lambda t: 3.55 + 0.98 * t
    m = lambda t: math.log10((math.sqrt(1 + 8 * 10**t) - 1) / 4)
    assert abs(m(-4) + 4) < 0.001 and abs(m(6) - (3 - math.log10(math.sqrt(2)))) < 0.001
    form = lambda v: f"$10^{{{v}}}$" if v else "1"
    frame(c, X, Y, (-2, 3.4), (-2, 2), (-2, -1, 0, 1, 2, 3), (-2, -1, 0, 1), "all rhodium, in multiples of $K$", "speed, in multiples of $kK$ (computed)", form=form)
    line(c, X, Y, lambda t: t, -2, 1.6, SHORE, dash="dashed", width=1.3)
    line(c, X, Y, lambda t: t / 2 - math.log10(math.sqrt(2)), -2, 3.4, SHORE, dash="dashed", width=1.3)
    line(c, X, Y, m, -2, 3.4, OTHER)
    say(c, X(1.35), Y(1.75) - 0.15, "slope 1: all are single", pos="left", color="mutedtext")
    say(c, X(1.35), Y(-0.15), "slope one half: pairs win", pos="right", color="mutedtext")
