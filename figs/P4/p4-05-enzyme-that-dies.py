"""P4, Chapter 5, fig:war-enzyme. An invented enzyme: a step of 50 kJ/mol and an unfolding of 300 kJ/mol with its middle at 45 °C."""

from _p4_05 import COLD, FULL, LINE, READY, WARM, ZERO, R, factor, frame, math, page, text

from chb.figlib import figure

H, E, DH, TM = 2.9, 50, 300, 45
rate = lambda t: factor(E, 25, t) / (1 + factor(DH, TM, t))        # noqa: E731, against the step alone at 25 °C
top = max(range(3000, 5500), key=lambda i: rate(i / 100)) / 100
low = lambda t: E - DH * (1 - 1 / (1 + factor(DH, TM, t)))         # noqa: E731, the slope in kJ/mol
assert abs(top - 40.5) < 0.1 and f"{rate(top) / rate(25):.2f}" == "2.27" and round(low(20)) == 50 and low(55) < -220


@figure("p4-05-enzyme-that-dies", size=(FULL, H), kind="graph",
        alt="Left, the speed of the enzyme against the temperature: it rises to a top near 40 degrees and then falls to almost nothing at 60. Right, the logarithm of the same speed against 1/T: "
            "a straight line in the cold, a rounded top, and a steep fall at the warm end, left.")
def enzyme(c):
    page(c, FULL, H)
    f = frame(c, (0, 65), (0, 2.6), (0.9, 0.95, 5.9, 6.2))
    f.axes("t", r"\mathrm{speed}", r"^\circ\mathrm{C}", "", xticks=(0, 20, 40, 60), yticks=(0, 1, 2), over=0.2)
    c.segment(f(top, 0), f(top, rate(top)), color=READY, width=0.8, dash="dashed")
    f.curve(rate, 0, 64, color=LINE, width=1.8, n=200)
    c.circle(f(top, rate(top)), 0.1, n=30, color=READY, fill="white", width=1.1)
    text(c, *f(top, rate(top)), "best at 40", READY, "above", gap=5, size="footnotesize")
    text(c, *f(27, 0.3), "folded", COLD, size="footnotesize")
    text(c, *f(50, 1.75), "unfolded", WARM, size="footnotesize")
    g = frame(c, (2.98, 3.7), (-3.2, 1.9), (8.2, 0.95, 12.2, 6.2))
    g.axes("1000/T", r"\ln(\mathrm{speed})", r"\mathrm{K}^{-1}", "", xticks=(3.0, 3.2, 3.4, 3.6), yticks=(), over=0.2)
    lg = lambda x: math.log(rate(1000 / x - ZERO))                  # noqa: E731
    step = lambda x: -E * 1e3 / R * (x / 1e3 - 1 / (25 + ZERO))     # noqa: E731
    c.segment(g(3.25, step(3.25)), g(3.09, step(3.09)), color="muted", width=0.9, dash="dashed")
    g.curve(lg, 3.0, 3.69, color=LINE, width=1.8, n=200)
    text(c, *g(3.45, lg(3.45)), "50 kJ/mol", COLD, "above right", gap=4, size="footnotesize")
    text(c, *g(3.06, lg(3.06)), "turned round", WARM, "right", gap=12, size="footnotesize")
    text(c, 8.55, 1.22, "warm", WARM, "right", gap=0, size="footnotesize")
    text(c, 12.1, 1.22, "cold", COLD, "left", gap=0, size="footnotesize")
