"""Q1, Chapter 4, fig:vib-error-spring-is-real. A toy with a steel spring, crossed out, and two nuclei in one cloud above the curve of their energy."""

from _q1_04 import BACK, FILL, GREY, INK, MOLE, MOST, NA, POTENTIAL, SQUARE, atom, cross, frame, math, np, page, stiff, text, tint
from _q1_04h2 import BEST, valley

from chb.figlib import figure
from chb.figlib import physics as pl

COLOURS = "real"
H = 3.1
bend = lambda x: stiff("H2") * ((x - BEST) * 1e-12) ** 2 / 2 * NA / 1000


@figure("q1-04-error-spring-is-real", size=(MOST, H), kind="drawing",
        alt="Left, two balls joined by a spring, crossed out. Right, two small nuclei in one purple cloud, and below them the curve of the energy with a dashed parabola that fits its floor.")
def real(c):
    page(c, MOST, H)
    y = 4.6
    pl.spring(c, (1.3, y), (4.2, y), coils=8, width=1.2)
    atom(c, 1.0, y, 0.55, "H")
    atom(c, 4.5, y, 0.55, "H")
    cross(c, 0.3, y - 1.2, 5.2, y + 1.2)
    text(c, 2.75, 2.6, "a toy with a spring", INK)
    c.segment((5.95, 0.6), (5.95, 7.3), color=GREY, width=0.5)
    f = frame(c, (20, 300), (0, 520), (7.1, 0.95, 11.5, 4.5))
    f.axes("R", r"\mathrm{energy}", xticks=(), yticks=(), over=(0.05, 0.2))
    xs = np.linspace(34, 300, 500)
    c.path([f(x, e) for x, e in zip(xs, valley(xs) * MOLE) if e <= 520], color=POTENTIAL, width=1.9)
    c.path([f(x, bend(x)) for x in xs if bend(x) <= 520 and x > 40], color=GREY, width=1.3, dash="dashed")
    xa, xb, y = 8.75, 9.85, 6.25
    dens = lambda u, v: (math.exp(-math.hypot(u - xa, v - y) / 0.42) + math.exp(-math.hypot(u - xb, v - y) / 0.42)) ** 2
    most = dens(xa, y)
    n = 56
    for i in range(n):
        for j in range(38):
            u, v = 9.3 + 3.4 * ((i + 0.5) / n - 0.5), y + 2.4 * ((j + 0.5) / 38 - 0.5)
            s = dens(u, v) / most
            if s > 0.02:
                a, b = 1.7 / n + 0.004, 1.2 / 38 + 0.004
                col = tint(SQUARE, 1 - 0.75 * min(1.0, s ** 0.6))
                c.path([(u - a, v - b), (u + a, v - b), (u + a, v + b), (u - a, v + b)], closed=True, color=None, fill=col, layer=BACK if s < 0.1 else FILL)
    for u in (xa, xb):
        c.circle((u, y), 0.075, n=24, color=INK, fill=INK)
    text(c, 10.7, 6.9, "one cloud", SQUARE, "right", gap=0)
