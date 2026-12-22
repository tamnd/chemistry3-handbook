"""F3, Chapter 13, fig:con-problem-fifteen-bars. How many of fifteen honest bars hold the true value: the chances."""

from _f3_13 import FIXED, READ, tint
from _f3_13d import CHANCE

from chb.figlib import FULL, figure


@figure("f3-13-problem-fifteen-bars", size=(FULL, 2.1), kind="graph",
        alt="Bars for the chance that exactly k of fifteen honest limits hold the true value. The largest are 10 and 11 with 21 percent each. 9 and 12 have about 16 and "
            "15 percent, 8 has 10 and 13 has 7. Below 5 no bar can be seen. An arrow marks 2, which is what was found.")
def problem_fifteen_bars(c):
    c.segment((0.6, 0), (13.1, 0), width=0.8)
    for k, p in enumerate(CHANCE):
        x = 1.1 + 0.77 * k
        c.polygon([(x - 0.27, 0), (x + 0.27, 0), (x + 0.27, 18 * p), (x - 0.27, 18 * p)], fill=tint(READ, 0.35), color=READ, width=0.7)
        c.label((x, 0), str(k), pos="below", size="footnotesize", tick=True)
        if p > 0.004:
            c.label((x, 18 * p), f"{100 * p:.0f}" if p > 0.01 else f"{100 * p:.1f}", pos="above", size="footnotesize", tick=True)
    c.arrow((1.1 + 0.77 * 2, 1.4), (1.1 + 0.77 * 2, 0.15), color=FIXED, width=1.1)
    c.text((1.1 + 0.77 * 2, 1.7), "found", pos="center", color=FIXED)
    c.text((0.6, 4.3), "chance in percent", pos="right", gap=0)
    c.text((6.9, -0.8), "number of bars that hold the true value", pos="center")
