"""Q2, Chapter 5, fig:sad-umbrella-curve. The energy of ammonia at each height of the nitrogen atom, by two methods."""
from _q2_05 import FULL, HYBRID, PASS, STRUT, WAVE, computed, figure, frame, np, num, page, umbrella, umbrella_curve


@figure("q2-05-umbrella-curve", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="A graph with two valleys and a hill in the middle. The horizontal axis is the height of the nitrogen atom over the plane of the three hydrogen atoms, from minus 60 to plus 60 picometres. The vertical axis is the energy. Two curves with open circles lie close together. Above the graph stand three small drawings of ammonia: nitrogen below, flat, and nitrogen above.")
def chart(c):
    page(c, FULL, 3.3)
    x0, y0, x1, y1 = 1.1, 1.15, 13.0, 5.5
    top = 45
    f = frame(c, (-62, 62), (0, top), (x0, y0, x1, y1))
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for t in range(-60, 61, 20):
        c.segment(f(t, 0), f(t, 0) + (0, 0.1), color="ink", width=0.8)
        c.text(f(t, 0) - (0, 0.28), num(t, 0), size="footnotesize")
    for t in range(0, top + 1, 10):
        c.segment(f(-62, t), f(-62, t) + (0.1, 0), color="ink", width=0.8)
        c.text(f(-62, t) - (0.12, 0), str(t), pos="left", gap=0, size="footnotesize")
    c.text(((x0 + x1) / 2, 0.35), STRUT + "height $h$ of the nitrogen atom over the plane, pm")
    c.text((x0 - 0.15, y1 + 0.4), STRUT + "energy, kJ/mol", pos="right", gap=0)
    x = np.linspace(-62, 62, 249)
    for method, color in (("B3LYP-D4", HYBRID), ("CCSD(T)", WAVE)):
        h, y, g, low, wall, _ = umbrella_curve(method)
        assert abs(float(g(low))) < 1e-3 and 30 < low < 45 and 15 < wall < 50
        v = g(x)
        c.path([f(a, b) for a, b in zip(x, v, strict=True) if b <= top], color=color, width=1.8)
        for a, b in zip(h, y, strict=True):
            for s in ((1, -1) if a else (1,)):
                if b <= top and a <= 62:
                    computed(c, f(s * a, b), color, r=2.0)
    b, r = umbrella_curve("B3LYP-D4"), umbrella_curve("CCSD(T)")
    c.text(f(0, max(b[4], r[4])) + (0, 0.42), STRUT + "pass", color=PASS, gap=0)
    c.text(f(0, 0) + (0, 0.95), STRUT + "B3LYP-D4/def2-TZVP", color=HYBRID, gap=0)
    c.text(f(0, 0) + (0, 0.45), STRUT + "CCSD(T)/aug-cc-pVTZ", color=WAVE, gap=0)
    for s in (-1, 1):
        c.text(f(s * r[3], 0) + (0, -0.0) + (s * 0, 1.15), STRUT + "valley", gap=0, size="footnotesize")
    for h in (-38, 0.01, 38):
        umbrella(c, (f(h, 0)[0], 7.35), h=h, scale=0.0105, rn=0.3, rh=0.22, bond=101 if abs(h) > 1 else 99)
