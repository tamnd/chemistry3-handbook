"""P7, Chapter 5, fig:nst-seventy-seven-errors. Prediction minus paper for the 77 numbers under the strip."""

from _p7 import GREY, page, tint
from _p7_05 import ROWS, WARMTH, errors, graph, say

from chb.figlib import BACK, FULL, MARK, figure

ERR = errors()
WORST = max(ERR, key=lambda k: abs(ERR[k]))
assert len(ERR) == 77 and WORST == (0.1, 10) and round(ERR[WORST], 3) == 1.005 and round(sum(abs(v) for v in ERR.values()) / 77, 2) == 0.27


@figure("p7-05-seventy-seven-errors", size=(FULL, 2.8), kind="graph",
        alt="Seven groups of eleven dots, one group for each molality from 0.002 to 0.1. In each group the temperature rises from left to right. The errors stay below 0.25 millivolts up to "
            "0.02. At 0.05 they are up to 0.4, at 0.07 up to 0.7, and at 0.1 up to 1.005, where one dot in a ring leaves the grey band.")
def all_errors(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 7), (-1.2, 1.2), (1.6, 1.3, 12.9, 6.2), [k + 0.5 for k in range(7)], (-1, -0.5, 0, 0.5, 1), "molality, mol/kg (in each group: 0 °C left, 90 °C right)",
              "prediction minus paper, mV", xl=[f"{m:g}" for m in ROWS[1:]], grid=False)
    c.path([f(0, -1), f(7, -1), f(7, 1), f(0, 1)], closed=True, color=None, fill=tint(GREY, 0.8), layer=BACK)
    c.segment(f(0, 0), f(7, 0), width=0.7)
    for k, m in enumerate(ROWS[1:]):
        if k:
            c.segment(f(k, -1.2), f(k, 1.2), width=0.4, color="muted")
        for t in WARMTH:
            p = f(k + 0.12 + 0.76 * t / 90, ERR[m, t])
            c.circle(p, 0.06, color="accent", fill="accent", layer=MARK)
            if (m, t) == WORST:
                c.circle(p, 0.15, width=1.1, layer=MARK)
    say(c, f(6.0, 1.09), "1.005 mV", pos="left", gap=2)
