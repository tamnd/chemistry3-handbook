"""S15, Chapter 1, fig:gra-lab-beans-spread. Ten single beans of an invented run, and an empty line for the reader."""

import statistics

from _s15 import MARK, page
from _s15_01 import BEAN, bean_run

from chb.figlib import WIDE, figure, tint

beans, mass, number = bean_run()
mean = statistics.fmean(beans)
assert round(mean, 3) == 0.194 and mass == 18.28 and number == 94 and round(mass / mean) == 94


@figure("s15-01-lab-beans-spread", size=(WIDE, 2.3), kind="graph",
        alt="Two number lines from 0.10 g to 0.30 g. On the upper line ten dots for the beans of our run, from 0.14 g to 0.23 g, and a line for their mean at 0.194 g. The lower line is empty, with the words: your ten beans.")
def lines(c):
    page(c, WIDE, 2.3)

    def x_of(m):
        return 0.8 + (m - 0.10) / 0.20 * 9.0

    for y, words in ((3.4, "our run, made up by a computer"), (0.95, "your ten beans")):
        c.segment((0.6, y), (10.0, y), width=1.0)
        for k in range(5):
            m = 0.10 + 0.05 * k
            c.segment((x_of(m), y - 0.1), (x_of(m), y + 0.1), width=0.8)
            c.text((x_of(m), y - 0.12), f"{m:.2f}" + (" g" if k == 4 else ""), pos="below", gap=2, size="footnotesize")
        c.text((0.6, y + (1.85 if y > 2 else 1.1)), words, pos="right", gap=0)
    seen = {}
    for m in beans:
        k = seen[m] = seen.get(m, 0) + 1
        c.circle((x_of(m), 3.4 + 0.24 + 0.3 * (k - 1)), 0.13, color=BEAN, fill=tint(BEAN, 0.5), width=0.6)
    c.segment((x_of(mean), 3.3), (x_of(mean), 4.55), color=MARK, width=1.0, dash="dashed")
    c.text((x_of(mean), 4.55), "mean 0.194 g", pos="above", gap=2, color=MARK)
