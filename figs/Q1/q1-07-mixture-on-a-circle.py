"""Q1, Chapter 7, fig:gue-circle. A mixture of two states as an arrow on a circle, and its energy against the angle."""

from _q1_07 import FULL, GAIN, GREY, INK, KINETIC, STEP, TOTAL, frame, math, np, page, solve, text

from chb.figlib import figure

H = 2.9
E = lambda d: math.cos(math.radians(d)) ** 2 * 2 + math.sin(math.radians(d)) ** 2 * 5 + 2 * math.sin(math.radians(d)) * math.cos(math.radians(d)) * STEP[0, 1]
LEVEL, V = solve(STEP[:2, :2])
BEST = math.degrees(math.atan2(V[1, 0], V[0, 0]))
assert round(BEST, 1) == 14.8 and abs(E(BEST) - LEVEL[0]) < 1e-9 and abs(E(BEST + 90) - LEVEL[1]) < 1e-9


@figure("q1-07-mixture-on-a-circle", size=(FULL, H), kind="graph",
        alt="Left: a circle with the axes c1 and c2. One arrow points 14.8 degrees over the c1 axis, a second one stands at a right angle to it. Right: the energy against the angle from 0 to 180 degrees, a wave with its "
            "lowest place 1.78 at 14.8 degrees and its highest 5.22 at 104.8 degrees.")
def circle(c):
    page(c, FULL, H)
    o, r = np.array([2.95, 3.35]), 2.2
    c.circle(o, r, color=GREY, width=0.9)
    c.arrow(o - (2.55, 0), o + (2.75, 0), color=INK, width=0.5)
    c.arrow(o - (0, 2.55), o + (0, 2.75), color=INK, width=0.5)
    text(c, *(o + (2.6, 0)), "$c_1$", INK, "below", gap=5)
    text(c, *(o + (0, 2.75)), "$c_2$", INK, "right", gap=5)
    d = lambda a: np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
    c.arrow(o, o + r * d(BEST), color=GAIN, width=2.0)
    c.arrow(o, o + r * d(BEST + 90), color=KINETIC, width=1.6, dash="dashed")
    c.right_angle(o, o + d(BEST), o + d(BEST + 90))
    c.arc(o, 1.35, 0, BEST, color=INK, width=0.7)
    text(c, *(o + 1.0 * d(-9)), "14.8°", INK, "below", gap=1)
    text(c, *(o + 1.4 * d(30)), "best", GAIN, "above", gap=1)
    text(c, *(o + 1.2 * d(128)), "worst", KINETIC, "left", gap=4)
    f = frame(c, (0, 180), (1, 6), (7.3, 1.0, 12.7, 6.2))
    f.axes("", "E/E_1", xticks=[0, 45, 90, 135, 180], yticks=[1, 2, 3, 4, 5, 6], xticklabels=["0°", "45°", "90°", "135°", "180°"], over=0.15)
    text(c, 10.0, 0.2, "angle of the arrow", INK)
    c.path([f(a, E(a)) for a in range(0, 181, 2)], color=TOTAL, width=1.7)
    for a, col, pos in ((BEST, GAIN, "below right"), (BEST + 90, KINETIC, "above")):
        c.point(f(a, E(a)), color=col, r=3.0)
        text(c, *f(a, E(a)), f"{E(a):.2f}", INK, pos, gap=4)
