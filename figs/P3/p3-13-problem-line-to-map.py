"""P3, Chapter 13, fig:sqz-problem-line-to-map. The constant of an invented reaction."""

from _p3_13 import GOLD, dot, page, ph

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-13-problem-line-to-map", size=(FULL, 2.9), kind="graph",
        alt="A straight line of the logarithm of K against 1000 over T that falls to the right. It passes plus 2.8 at 2.6, "
            "zero at 3.0 and minus 2.8 at 3.4.")
def problem_line_to_map(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (2.4, 3.6), (-5, 5), box=(1.5, 1.05, 10.8, 6.4))
    f.axes("1000/T", "\\ln K", "K^{-1}", "", xticks=(2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6), yticks=range(-5, 6), yticklabels=[str(v).replace("-", "−") if v % 2 == 0 else "" for v in range(-5, 6)])
    c.segment(f(2.4, 0), f(3.6, 0), width=0.9)
    f.curve(([2.4, 3.6], [4.2, -4.2]), color=GOLD, width=2.0)
    for u in (2.6, 3.0, 3.4):
        dot(c, f(u, -7 * (u - 3)), GOLD, r=0.1)
    c.text(f(3.15, 3.6), "$\\mathrm{A \\rightleftharpoons 2\\,B}$", color=GOLD)
