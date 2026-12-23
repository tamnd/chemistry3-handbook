"""Q1, Chapter 2, fig:box-curvature-by-finger. A curve with the circle that fits a hill and the one that fits a valley, and a straight place between."""

from _q1_02 import FULL, INK, KINETIC, MOST, PLUS, POTENTIAL, frame, math, page, text

from chb.figlib import figure

H = 1.75


def curve(x):
    return 1.1 * math.sin(x) * (1 + 0.12 * x)


def slopes(x, h=1e-4):
    return (curve(x + h) - curve(x - h)) / 2 / h, (curve(x + h) - 2 * curve(x) + curve(x - h)) / h / h


@figure("q1-02-curvature-by-finger", size=(MOST, H), kind="graph",
        alt="A wavy curve. A circle lies under its hill and fits it, with the word minus. A smaller circle lies over its valley, with the word plus. Between them a straight line touches the "
            "curve where the bend is zero.")
def bends(c):
    page(c, MOST, H)
    f = frame(c, (0, 7.4), (-2.3, 1.75), (1.2, 0.2, 11.7, 4.15))
    unit = f.kx                                      # one unit of x in cm; y has its own
    pts = f.fn(curve, 0.05, 7.3)
    c.path(pts, color=PLUS, width=2.2)

    def place(x):
        a, b = slopes(x)
        a, b = a * f.ky / unit, b * f.ky / unit / unit
        r = (1 + a * a) ** 1.5 / b
        p = f(x, curve(x))
        n = math.hypot(a, 1)
        return p, (p[0] - a / n * r, p[1] + 1 / n * r), abs(r), a

    hill = max((i / 100 for i in range(314)), key=curve)
    valley = min((i / 100 for i in range(314, 628)), key=curve)
    flat = min((i / 100 for i in range(250, 400)), key=lambda x: abs(slopes(x)[1]))
    for x, col, words, dy in ((hill, KINETIC, "bend negative", -0.35), (valley, POTENTIAL, "bend positive", 0.35)):
        p, m, r, _ = place(x)
        c.circle(m, r, n=120, color=col, width=1.0)
        c.circle(p, 0.07, n=30, color=col, fill=col)
        text(c, m[0], m[1] + dy * 0.3, words.split()[1], col)
    p, _, _, a = place(flat)
    n = math.hypot(a, 1)
    c.segment((p[0] - 1.3 / n, p[1] - 1.3 * a / n), (p[0] + 1.3 / n, p[1] + 1.3 * a / n), color=INK, width=1.0, dash="dashed")
    c.circle(p, 0.07, n=30, color=INK, fill=INK)
    text(c, p[0] + 0.55, p[1] + 1.1, "straight: bend zero", INK, "right", gap=3)
    c.segment((p[0] + 0.62, p[1] + 1.0), (p[0] + 0.12, p[1] + 0.16), color=INK, width=0.4)
    assert FULL
