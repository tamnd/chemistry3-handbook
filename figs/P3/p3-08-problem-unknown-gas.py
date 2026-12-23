"""P3, Chapter 8, fig:fug-problem-gas. Lines of a gas by the equation of Peng and Robinson with its dome. The text of the exercise asks for the name."""

from _p3_08 import LIQUID, WARM, CRITICAL, boils, dot, line, page, peng, physics, press, tint, words

from chb.figlib import FULL, figure

GAS = "NH3"
TS = ((360, WARM[0]), (380, WARM[1]), (405.6, "ink"), (440, WARM[3]), (480, WARM[4]))


@figure("p3-08-problem-unknown-gas", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Pressure against volume of a gas without a name, with a dome. Lines at 360, 380, 406, 440 and 480 K. The line at 380 K is flat at 72 bar from 0.05 to 0.27 L/mol. The line at 406 K "
            "touches the top of the dome at 114 bar and 0.09 L/mol.")
def unknown(c):
    page(c, FULL, 3.4)
    f = physics.Frame(c, (0, 0.5), (0, 200), box=(1.2, 1.1, 11.9, 7.7))
    tc, pc = CRITICAL[GAS][:2]
    dome = [boils(GAS, tc * (0.8 + 0.1995 * k / 40)) for k in range(41)]
    vc = 0.3074 * 0.083145 * tc / pc
    p, vl, vg = boils(GAS, 380)
    assert (round(p, 1), round(vl, 3), round(vg, 3), round(vc, 3)) == (71.9, 0.047, 0.266, 0.091), (p, vl, vg, vc)
    pts = [(l, q) for q, l, _ in dome] + [(vc, pc)] + [(g, q) for q, _, g in dome[::-1] if g < 0.6]
    inside = [tuple(f(min(v, 0.5), q)) for v, q in pts]
    c.path([tuple(f(pts[0][0], 0)), *inside, tuple(f(0.5, 0))], closed=True, fill=tint(LIQUID, 0.6), color=None)
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], yticks=(0, 50, 100, 150, 200))
    line(c, f, pts, "ink", 1.0, "dashed")
    for (T, col), up in zip(TS, (-0.32, -0.04, 0.14, 0.32, 0.45)):
        t = tc if T == 405.6 else T
        a, b = peng(GAS, t)
        def run(v0, v1, n=300):
            return [(v, press(v, t, a, b)) for v in (v0 * (v1 / v0) ** (k / n) for k in range(n + 1))]
        w = 2.2 if T == 405.6 else 1.6
        if t < tc:
            q, l, g = boils(GAS, t)
            line(c, f, run(l * 0.85, l), col, w)
            line(c, f, [(l, q), (g, q)], col, w)
            line(c, f, run(g, 0.5), col, w)
        else:
            line(c, f, run(b * 1.2, 0.5), col, w)
        words(c, 12.0, f(0, press(0.5, t, a, b))[1] + up, f"{T:g} K", col, pos="right")
    dot(c, f(vc, pc), "ink", 0.1)
    words(c, 0.1, 8.15, "pressure in bar", "mutedtext", pos="right")
    words(c, 6.5, 0.35, "volume of one mole in L")
