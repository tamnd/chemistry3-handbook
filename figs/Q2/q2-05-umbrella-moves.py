"""Q2, Chapter 5, fig:sad-umbrella-moves. The still picture of the moving figure: ammonia with the nitrogen atom at 20 pm, and a ball at the same height on the curve."""
from _q2_05 import FULL, HYBRID, PASS, STRUT, figure, frame, np, num, page, umbrella, umbrella_curve


@figure("q2-05-umbrella-moves", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Left: ammonia, with the blue nitrogen atom 20 picometres over the plane of the three hydrogen atoms. Right: the energy curve with two valleys and a hill in the middle. A ball sits at 20 picometres, on the right slope of the hill, and an arrow points down the slope to the valley.")
def chart(c):
    page(c, FULL, 2.6)
    _, _, g, low, wall, _ = umbrella_curve("B3LYP-D4")
    umbrella(c, (2.6, 3.1), h=20, scale=0.0165, rn=0.45, rh=0.34, bond=100)
    c.text((2.6, 1.2), STRUT + "nitrogen 20 pm over the plane", gap=0, size="footnotesize")
    x0, y0, x1, y1 = 6.6, 1.15, 13.0, 5.6
    f = frame(c, (-62, 62), (0, 45), (x0, y0, x1, y1))
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for t in (-40, -20, 0, 20, 40):
        c.segment(f(t, 0), f(t, 0) + (0, 0.1), color="ink", width=0.8)
        c.text(f(t, 0) - (0, 0.28), num(t, 0), size="footnotesize")
    for t in (0, 20, 40):
        c.segment(f(-62, t), f(-62, t) + (0.1, 0), color="ink", width=0.8)
        c.text(f(-62, t) - (0.12, 0), str(t), pos="left", gap=0, size="footnotesize")
    c.text(((x0 + x1) / 2, 0.35), STRUT + "height of the nitrogen atom, pm")
    c.text((x0 - 0.15, y1 + 0.4), STRUT + "energy, kJ/mol", pos="right", gap=0)
    x = np.linspace(-62, 62, 249)
    v = g(x)
    c.path([f(a, b) for a, b in zip(x, v, strict=True) if b <= 45], color=HYBRID, width=1.8)
    e = float(g(20))
    assert 0 < e < wall and 20 < low
    c.point(f(20, e), color=PASS, r=5)
    c.arrow(f(23, float(g(23))) + (0.25, 0.1), f(33, float(g(33))) + (0.25, 0.25), color=PASS, width=1.2)
