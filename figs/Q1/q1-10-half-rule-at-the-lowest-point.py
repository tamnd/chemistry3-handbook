"""Q1, Chapter 10, fig:ion-half-rule. The ratio of the potential to the kinetic energy along the distance, exact."""

from _q1_10 import FULL, GREY, INK, TOTAL, curve, exact, figure, frame, level_axis, line, page, text, upright

H = 2.7
EK, EP = curve(1), curve(2)
assert [round(exact(R)[2] / exact(R)[1], 3) for R in (1.0, 2.0, 3.0, 4.0, 6.0, 10.0)] == [-1.464, -2.001, -2.216, -2.246, -2.116, -2.008]


@figure("q1-10-half-rule-at-the-lowest-point", size=(FULL, H), kind="graph",
        alt="The ratio of potential to kinetic energy against the distance. The curve comes from minus 1.46 at 1 bohr, falls through minus 2 at the best distance of 2.00 bohr, is lowest near 4 bohr at minus 2.25, and comes back towards minus 2 far away. A dashed line marks minus 2.")
def ratio(c):
    page(c, FULL, H)
    f = frame(c, (1, 12), (-2.4, -1.4), (1.6, 1.0, 12.7, 5.9))
    upright(c, f, (-2.4, -2.2, -2.0, -1.8, -1.6, -1.4), name=r"E_\mathrm{p}/E_\mathrm{k}", unit="", over=0.3)
    level_axis(c, f, range(1, 11))
    c.segment(f(1, -2), f(12, -2), color=GREY, width=1.0, dash="dashed")
    line(c, f, lambda x: EP(x) / EK(x), 1, 12, TOTAL, 2.0, n=220)
    c.point(f(2, -2), color=INK, r=3)
    text(c, *f(2, -2), "2.00 bohr, the lowest place", pos="above right", gap=4)
    text(c, *f(11.9, -2), "far away", pos="above left", gap=3)
    text(c, *f(4.3, -2.25), "nothing special here, and no rule", pos="below right", gap=4)
