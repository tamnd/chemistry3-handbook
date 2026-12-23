"""Q1, Chapter 2, fig:box-error-tunnel-loses-energy. Left the wrong picture, right the right one."""

from _q1_02 import FULL, INK, PLUS, POTENTIAL, TOTAL, block, cross, frame, math, np, page, text, wave

from chb.figlib import figure

H = 2.6


@figure("q1-02-error-tunnel-loses-energy", size=(FULL, H), kind="graph",
        alt="Two pictures of a wall with a wave. Left, crossed out: the line of the energy slopes down inside the wall and goes on lower, and the wave behind it is longer. Right: the line of the energy is straight from "
            "end to end, and the wave behind the wall is lower with the same length.")
def loses(c):
    page(c, FULL, H)
    for x0, wrong in ((0.4, True), (7.1, False)):
        f = frame(c, (-2.0, 2.0), (0, 5.2), (x0, 0.9, x0 + 6.0, 5.9))
        d = 0.25
        block(c, f(0, 0)[0], f(0, 0)[1], f(d, 0)[0], f(0, 5)[1])
        c.path([f(-2, 0), f(0, 0), f(0, 5), f(d, 5), f(d, 0), f(2, 0)], color=POTENTIAL, width=1.6)
        a = 1.9
        b = 1.0 if wrong else a
        k = 2 * math.pi / 0.9
        q = 2 * math.pi / (0.9 * math.sqrt(a / b))
        c.path([f(-2, a), f(0, a), f(d, b), f(2, b)], color=TOTAL, width=0.9)
        unit = f(0, 1)[1] - f(0, 0)[1]
        wave(c, [(f(x, 0)[0], f(0, a)[1] + 0.95 * unit * math.cos(k * x)) for x in np.linspace(-2, 0, 300)], f(0, a)[1])
        wave(c, [(f(x, 0)[0], f(0, b)[1] + 0.35 * unit * math.cos(q * (x - d))) for x in np.linspace(d, 2, 300)], f(0, b)[1])
        xs = np.linspace(0, d, 30)
        lift = lambda x: f(0, a + (b - a) * x / d)[1] + unit * 0.95 * (0.35 / 0.95) ** (x / d)
        c.path([(f(x, 0)[0], lift(x)) for x in xs], color=PLUS, width=1.7)
        text(c, *f(-1.7, 3.6), "energy", INK, "right", gap=0)
        c.segment(f(-1.45, 3.35), f(-1.55, a + 0.05), color=INK, width=0.5)
        if wrong:
            cross(c, *f(-1.9, 0.2), *f(1.9, 5.0))
        text(c, *f(0, 0), r"\strut wrong" if wrong else r"\strut right", INK, "below", gap=6)
