"""F3, Chapter 9, fig:fit-sulfur-dioxide-residuals. The residuals of the five gas standards with the bars of their means."""

import statistics

from _f3_09 import FRACTION, ORDER, REST, RUNS, SO2, frame

from chb.figlib import WIDE, figure

X = [FRACTION[k] for k in ORDER]
D = [1e4 * d for d in SO2.d]
U = [1e4 * statistics.stdev(RUNS[k]) / 10 ** 0.5 for k in ORDER]
assert [round(v, 1) for v in D] == [-4.8, 10.1, -5.1, -1.6, 1.4] and [round(v, 1) for v in U] == [6.6, 4.7, 6.4, 6.4, 7.5]


@figure("f3-09-sulfur-dioxide-residuals", size=(WIDE, 2.0), kind="graph",
        alt="The residuals of five means in ten-thousandths of the ratio, with a bar of one uncertainty to each side: -4.8, 10.1, "
            "-5.1, -1.6 and 1.4. Four bars reach zero. That of S097, from 5.4 to 14.8, does not.")
def sulfur_dioxide_residuals(c):
    f = frame(c, (36, 64), (-14, 17), (0, 0, 9.0, 3.7), x="x", y=r"10^4\,d", xunit="µmol/mol", xticks=(40, 45, 50, 55, 60),
              yticks=(-10, 0, 10), xat=-14)
    c.segment(f(36, 0), f(64, 0), width=0.8)
    f.errorbars(X, D, yerr=U, color=REST, r=2.4, cap=5)
    for k, x, d, u in zip(ORDER, X, D, U, strict=True):
        c.text(f(x, d), k, pos="right", size="footnotesize", gap=5)
