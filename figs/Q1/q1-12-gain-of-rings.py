"""Q1, Chapter 12, fig:huc-gain-of-rings. The sum of x of the ring minus the sum of x of the open chain with as many atoms."""

from _q1_12 import FULL, GAIN, KINETIC, STRUT, chain, cloud, frame, math, page, ring

from chb.figlib import figure

VALUES = {4: -0.472, 6: 1.012, 8: 0.139, 10: 0.891, 12: 0.336, 14: 0.842}


@figure("q1-12-gain-of-rings", size=(FULL, 2.85), kind="graph",
        alt="Six points for rings with 4 to 14 atoms, joined by a thin line that goes up and down like a saw. Rings of 6, 10 and 14 stand at 1.012, 0.891 and 0.842. "
            "Rings of 4, 8 and 12 stand at minus 0.472, 0.139 and 0.336. A dashed line at 0.727 marks the value of large rings.")
def saw(c):
    page(c, FULL, 2.85)
    f = frame(c, (3, 15), (-0.6, 1.2), (1.6, 1.2, 12.4, 6.35))
    ys = (-0.5, 0, 0.5, 1.0)
    f.axes("N", r"\text{gain}/|\beta|", "", "", xticks=(4, 6, 8, 10, 12, 14), yticks=ys, yticklabels=[f"{y:g}".replace("-", "{-}") for y in ys], xat=-0.6)
    f.curve(((3, 15), (0, 0)), color="ink", width=0.9)
    limit = 2 - 4 / math.pi
    assert round(limit, 3) == 0.727
    f.curve(((3, 15), (limit, limit)), color="muted", width=0.9, dash="dashed")
    c.label(tuple(f(3.15, limit)), "0.727", pos="above right", gap=2, size="footnotesize", color="muted", tick=True)
    f.curve((list(VALUES), list(VALUES.values())), color="muted", width=0.7)
    for n, v in VALUES.items():
        got = cloud(n, ring(n), n)[3] - cloud(n, chain(n), n)[3]
        assert abs(got - v) < 0.0006, (n, got)
        good = n % 4 == 2
        f.point(n, v, color=GAIN if good else KINETIC, r=3.2, hollow=not good)
        c.label(tuple(f(n, v)), f"{v:.3f}".replace("-", "{-}"), pos="above" if good or n == 8 else "right" if n == 4 else "below", gap=14 if n == 8 else 6, size="footnotesize", tick=True)
    c.label((10.6, 6.55), "4n + 2", pos="left", color=GAIN)
    c.text((10.7, 6.55), STRUT + "electrons", pos="right", gap=0, color=GAIN)
    c.label((10.6, 1.75), "4n", pos="left", color=KINETIC)
    c.text((10.7, 1.75), STRUT + "electrons", pos="right", gap=0, color=KINETIC)
