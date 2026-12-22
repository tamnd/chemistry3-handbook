"""F3, Chapter 1, fig:val-problem-last-digits. How often each last digit stands in the 95 results of the class."""

from _f3_01 import CLASS, MEAN, READ, math, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

VALUES = [v for row in CLASS.values() for v in row if v != 0.0466]
COUNTS = [sum(f"{v:.4f}"[-1] == str(k) for v in VALUES) for k in range(10)]
assert len(VALUES) == 95 and COUNTS == [9, 8, 8, 12, 10, 9, 14, 9, 7, 9]
assert f"{math.sqrt(95 * 0.1 * 0.9):.1f}" == "2.9" and f"{math.sqrt(sum((n - 9.5) ** 2 for n in COUNTS) / 10):.1f}" == "2.0"
assert sum(f"{v:.4f}"[3] in "78" for v in VALUES) == 92


@figure("f3-01-problem-last-digits", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="Ten bars for the last digits 0 to 9, with the heights 9, 8, 8, 12, 10, 9, 14, 9, 7 and 9. A dashed line stands at 9.5.")
def problem_last_digits(c):
    f = ph.Frame(c, (-0.7, 9.7), (0, 16))
    f.axes("", "", xticks=range(10), yticks=(0, 5, 10, 15), grid=False, over=(0, 0))
    c.text(f(9.7, -2.5), "Last digit", pos="left", gap=0)
    c.text(f(-0.45, 15.4), "Number of results", pos="right", gap=0)
    for k, n in enumerate(COUNTS):
        c.polygon([f(k - 0.36, 0), f(k + 0.36, 0), f(k + 0.36, n), f(k - 0.36, n)], color=READ, width=0.8, fill=tint(READ, 0.6))
        c.text(f(k, n - (1.5 if n == 10 else 0.9)), str(n), pos="center")
    c.segment(f(-0.7, 9.5), f(9.7, 9.5), color=MEAN, width=1.1, dash="dashed")
