"""P4, Chapter 5, fig:war-ten-degree-dial. The still picture of interactive/ten-degree-dial: 53 kJ/mol, from 25 to 35 °C."""

from _p4_05 import COLD, FULL, INK, LINE, WARM, area, bar, factor, frame, page, text

from chb.figlib import figure

H, E, T = 2.6, 53, 25
UP = factor(E, T, T + 10)
assert f"{UP:.2f}" == "2.00"


@figure("p4-05-ten-degree-dial", size=(FULL, H), kind="graph",
        alt="Left, a curve of the constant against the temperature with a step from 25 to 35 degrees; its height doubles. Right, two bars, 1 and 2.00, for a barrier of 53 "
            "kilojoules per mole.")
def dial(c):
    page(c, FULL, H)
    f = frame(c, (0, 60), (0, 7), (0.9, 0.95, 7.2, 5.8))
    f.axes("t", r"k/k_{25}", r"^\circ\mathrm{C}", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(0, 2, 4, 6), over=0.25)
    area(c, f, [(T, 0), (T + 10, 0), (T + 10, 7), (T, 7)], LINE, 0.88)
    f.curve(lambda t: factor(E, 25, t), 0, 55, color=LINE, width=1.4)
    for t, col in ((T, COLD), (T + 10, WARM)):
        c.segment(f(t, 0), f(t, factor(E, 25, t)), color=col, width=1.0)
        c.circle(f(t, factor(E, 25, t)), 0.1, n=30, color=col, fill=col)
    x, y0, h = 11.1, 1.35, 1.7
    for dx, v, col, w in ((-0.8, 1, COLD, r"25\,°C"), (0.8, UP, WARM, r"35\,°C")):
        bar(c, x + dx, y0, 1.2, h * v, col)
        text(c, x + dx, y0 + h * v, f"{v:.2f}" if v > 1 else "1", col, "above", gap=3)
        text(c, x + dx, y0 - 0.3, w, col, size="footnotesize")
    c.segment((x - 1.7, y0), (x + 1.7, y0), width=0.8)
    text(c, x, 5.85, r"$E_\mathrm{a} = 53$ kJ/mol", INK)
