"""P4, Chapter 8, fig:pas-line-of-eyring. ln(k/T) against 1000/T for the five constants of 1921."""

from _p4_08 import FULL, GAS, INK, PASS, SMALL, WAY, dots, frame, page, text

from chb.figlib import figure

W, H = 0.9 * FULL, 2.9
assert round(GAS.b, 1) == -12141.7
A, B = 3.00, 3.25                                         # the ends of the step under the line, in 1000/K
DROP = GAS.line(A / 1e3) - GAS.line(B / 1e3)
assert round(DROP, 2) == 3.04


@figure("p4-08-line-of-eyring", size=(W, H), kind="graph",
        alt="The logarithm of k over T against 1000 over T. Five filled points lie on a falling straight line, from minus 11.1 at 65 degrees to minus 16.0 at 25 degrees. A step under the line "
            "shows the slope: it falls by 3.04 over 0.25. The slope gives 101.0 kilojoules per mole.")
def eyring(c):
    page(c, W, H)
    f = frame(c, (2.9, 3.42), (-17, -10), (1.15, 0.95, 9.9, 6.4))
    f.axes("1000/T", r"\ln(k/T)", r"\mathrm{K}^{-1}", "", xticks=(2.9, 3.0, 3.1, 3.2, 3.3, 3.4), yticks=range(-17, -9), over=0.25)
    f.curve(lambda x: GAS.line(x / 1e3), 2.91, 3.41, color=WAY, width=1.6)
    dots(c, f, GAS.x * 1e3, GAS.y, INK, 2.3)
    for x, y, t, pos in zip(GAS.x * 1e3, GAS.y, (25, 35, 45, 55, 65), ("above right",) * 5, strict=True):
        c.text(f(x, y), rf"{t}\,°C", pos=pos, gap=4, size=SMALL, color=INK)
    ya, yb = GAS.line(A / 1e3), GAS.line(B / 1e3)
    c.path([f(A, ya), f(A, yb), f(B, yb)], color=PASS, width=1.1)
    c.text(f(A, (ya + yb) / 2 - 0.4), "3.04", pos="left", gap=4, color=PASS)
    c.text(f((A + B) / 2, yb), "0.25", pos="below", gap=4, color=PASS)
    c.label(f(2.93, -15.75), r"\Delta H^\ddagger = R \cdot \frac{3.04}{0.25 \cdot 10^{-3}\,\mathrm{K}^{-1}} = 101.0\,\mathrm{kJ/mol}", pos="right", gap=0, color=PASS)
