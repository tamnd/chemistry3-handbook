"""P3, Chapter 5, fig:low-melt-jump. The entropy of benzoic acid around its melting point."""

from _p3_05 import ENTROPY, HEAT, LIQUID, SOLID, S, curve, dot, draw, grey, page, physics, top, words

from chb.figlib import FULL, figure


@figure("p3-05-jump-at-melting", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Entropy against temperature from 300 to 410 K. It climbs from 169 to 215.19 at 395.52 K, jumps upright by 45.5 to 260.70, and climbs on a little steeper as a liquid.")
def jump(c):
    page(c, FULL, 2.8)
    f = physics.Frame(c, (300, 416), (160, 285), box=(1.2, 1.1, 13.0, 6.2))
    f.axes("", "", "", "", xticks=(300, 320, 340, 360, 380, 400), yticks=(175, 200, 225, 250, 275))
    m = SOLID[-1][0]
    a, b = SOLID[-1][2], LIQUID[0][2]
    assert (round(a, 2), round(b, 2)) == (215.19, 260.70), (a, b)
    assert LIQUID[0][1] > SOLID[-1][1]
    draw(c, f, curve(S, 300, m), ENTROPY, 2.0)
    draw(c, f, curve(lambda T: S(T, LIQUID), m, LIQUID[-1][0]), ENTROPY, 2.0)
    c.arrow(tuple(f(m, a)), tuple(f(m, b)), color=HEAT, width=2.0)
    for v in (a, b):
        dot(c, f(m, v), ENTROPY)
    words(c, *(f(m, a) + (0.2, -0.2)), f"{a:.2f}", ENTROPY, pos="right")
    words(c, *(f(m, b) + (-0.2, 0.15)), f"{b:.2f}", ENTROPY, pos="left")
    words(c, *(f(m, (a + b) / 2) + (-0.2, 0)), f"melting at 395.52 K: + {b - a:.1f}", HEAT, pos="left")
    grey(c, *f(340, 182), "crystal")
    grey(c, *(f(405, 278) + (0, 0.15)), "liquid")
    top(c, 6.8, r"$S_\mathrm{m}$ \strut in J/(mol K)")
    words(c, 7.1, 0.35, "temperature in K")
