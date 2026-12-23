"""Q1, Chapter 10, fig:ion-two-costs. The exact kinetic and potential energy along the distance, each counted from the free atom."""

from _q1_10 import FULL, GREY, INK, KINETIC, POTENTIAL, TOTAL, curve, exact, figure, frame, level_axis, line, math, page, text, tint, upright

H = 3.5
EK, EP, E = curve(1), curve(2), curve(0)


def zero(g, a, b):
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if g(a) * g(m) > 0 else (a, m)
    return a


CK, CP = zero(lambda x: EK(x) - 0.5, 2, 3.5), zero(lambda x: EP(x) + 1, 3, 5)
assert (round(CK, 2), round(CP, 2)) == (2.70, 3.66)
assert [round(v, 3) for v in exact(2.0)] == [-0.603, 0.602, -1.205] and math.isclose(EK(4.0), exact(4.0)[1], abs_tol=2e-4)


@figure("q1-10-weigh-the-two-costs", size=(FULL, H), kind="graph",
        alt="Three curves against the distance of the protons. From the right, the red kinetic energy falls below zero and the green potential energy rises a little above zero. At 3.66 bohr the green curve crosses zero and dives, at 2.70 bohr the red one crosses zero and climbs. The black sum has its lowest place at 2.00 bohr, where red is high and green is low. The part beyond 3.66 bohr is shaded.")
def costs(c):
    page(c, FULL, H)
    f = frame(c, (1, 9.4), (-0.3, 0.3), (1.5, 0.9, 12.6, 8.0))
    c.path([f(CP, -0.3), f(9.4, -0.3), f(9.4, 0.3), f(CP, 0.3)], closed=True, color=None, fill=tint("#F59E0B", 0.86), layer=0)
    upright(c, f, (-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3), name=r"\mathrm{energy\ minus\ that\ of\ the\ parts}", over=0.3)
    level_axis(c, f, range(1, 9), at=-0.3)
    c.segment(f(1, 0), f(9.4, 0), color=INK, width=0.8)
    line(c, f, lambda x: EK(x) - 0.5, 1, 9.4, KINETIC, 2.0, n=200)
    line(c, f, lambda x: EP(x) + 1, 1, 9.4, POTENTIAL, 2.0, n=200)
    line(c, f, lambda x: E(x) + 0.5, 1, 9.4, TOTAL, 2.0, n=200)
    c.segment(f(2, -0.3), f(2, 0.3), color=GREY, width=0.7, dash="dashed")
    text(c, *f(2.0, 0.27), "best place", pos="right", gap=3)
    for x, col, words, pos in ((CK, KINETIC, "2.70", "above right"), (CP, POTENTIAL, "3.66", "below right")):
        c.point(f(x, 0), color=col, r=2.6)
        text(c, *f(x, 0), words, col, pos, gap=3)
    text(c, *f(2.1, 0.12), "kinetic", KINETIC, "right", gap=4)
    text(c, *f(2.75, -0.17), "potential", POTENTIAL, "right", gap=0)
    text(c, *f(4.6, -0.075), "sum", TOTAL, "below right", gap=3)
    text(c, *f(6.5, 0.22), "here the kinetic energy is lower", gap=0)
    text(c, *f(6.5, 0.18), "and the potential energy is higher", gap=0)
