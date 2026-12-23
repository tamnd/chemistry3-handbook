"""P4, Chapter 5, fig:war-two-ways. Two ways with 50 and 100 kJ/mol, equally fast at 350 K, and their sum."""

from _p4_05 import COLD, LINE, READY, USED, WARM, WIDE, R, frame, math, page, text

from chb.figlib import figure

H, TX = 2.9, 350
y = lambda e, x: -e * 1e3 / R * (x / 1e3 - 1 / TX)          # noqa: E731, x = 1000/T; zero at the crossing
both = lambda x: math.log(math.exp(y(50, x)) + math.exp(y(100, x)))       # noqa: E731
w1 = lambda t: 1 / (1 + math.exp(y(100, 1000 / t) - y(50, 1000 / t)))     # noqa: E731
assert [f"{50 * w1(t) + 100 * (1 - w1(t)):.1f}" for t in (300, 325, 350, 375, 400)] == ["52.7", "60.5", "75.0", "87.9", "94.8"]


@figure("p4-05-two-ways-at-once", size=(WIDE, H), kind="graph",
        alt="The logarithm of the constant against 1/T from 2.4 to 3.4 per 1000 kelvin. Two thin straight lines cross in the middle. The thick line of their sum follows the flat one in the "
            "cold, right, and the steep one in the warm, left.")
def ways(c):
    page(c, WIDE, H)
    f = frame(c, (2.4, 3.4), (-5.5, 6), (0.9, 0.95, 8.8, 6.3))
    f.axes("1000/T", r"\ln k", r"\mathrm{K}^{-1}", "", xticks=(2.4, 2.6, 2.8, 3.0, 3.2, 3.4), yticks=(), over=0.25)
    c.segment(f(2.4, y(50, 2.4)), f(3.38, y(50, 3.38)), color=USED, width=0.9)
    c.segment(f(2.4, y(100, 2.4)), f(3.3, y(100, 3.3)), color=READY, width=0.9)
    f.curve(both, 2.41, 3.38, color=LINE, width=2.2)
    text(c, *f(2.62, y(50, 2.62)), "50 kJ/mol", USED, "below left", gap=2, size="footnotesize")
    text(c, *f(3.2, y(100, 3.2)), "100 kJ/mol", READY, "below left", gap=2, size="footnotesize")
    text(c, *f(2.86, both(2.86)), "what you measure", LINE, "above right", gap=4)
    text(c, 1.1, 1.25, "warm", WARM, "right", gap=0, size="footnotesize")
    text(c, 8.7, 6.1, "cold", COLD, "left", gap=0, size="footnotesize")
