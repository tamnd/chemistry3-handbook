"""P4, Chapter 5, fig:war-two-steps. Two steps in a row with 80 and 16 kJ/mol, equally fast at 330 K, and what is measured."""

from _p4_05 import COLD, LINE, READY, USED, WARM, WIDE, R, frame, math, page, text

from chb.figlib import figure

H, TX = 2.9, 330
y = lambda e, x: -e * 1e3 / R * (x / 1e3 - 1 / TX)          # noqa: E731
both = lambda x: -math.log(math.exp(-y(80, x)) + math.exp(-y(16, x)))     # noqa: E731


def slope(t):
    a, b = math.exp(-y(80, 1000 / t)), math.exp(-y(16, 1000 / t))
    return (80 * a + 16 * b) / (a + b)


assert [round(slope(t)) for t in (290, 330, 370)] == [78, 48, 21]


@figure("p4-05-two-steps-in-a-row", size=(WIDE, H), kind="graph",
        alt="The logarithm of the constant against 1/T from 2.5 to 3.6 per 1000 kelvin. Two thin straight lines cross. The thick measured line runs below both: along the steep one in the cold, "
            "right, and along the flat one in the warm, left.")
def steps(c):
    page(c, WIDE, H)
    f = frame(c, (2.5, 3.6), (-5.5, 4), (0.9, 0.95, 8.8, 6.3))
    f.axes("1000/T", r"\ln k", r"\mathrm{K}^{-1}", "", xticks=(2.6, 2.8, 3.0, 3.2, 3.4, 3.6), yticks=(), over=0.25)
    c.segment(f(2.65, y(80, 2.65)), f(3.58, y(80, 3.58)), color=READY, width=0.9)
    c.segment(f(2.52, y(16, 2.52)), f(3.58, y(16, 3.58)), color=USED, width=0.9)
    f.curve(both, 2.52, 3.55, color=LINE, width=2.2)
    text(c, *f(2.75, y(80, 2.75)), "80 kJ/mol", READY, "right", gap=8, size="footnotesize")
    text(c, *f(3.4, y(16, 3.4)), "16 kJ/mol", USED, "above", gap=4, size="footnotesize")
    text(c, *f(2.98, both(2.98)), "what you measure", LINE, "below left", gap=8)
    text(c, 1.1, 1.25, "warm", WARM, "right", gap=0, size="footnotesize")
    text(c, 8.7, 6.1, "cold", COLD, "left", gap=0, size="footnotesize")
