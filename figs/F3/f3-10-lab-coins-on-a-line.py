"""F3, Chapter 10, fig:odd-lab-coins-on-a-line. Twenty simulated coins as dots, with their mean and their median."""

from _f3_10 import FAR, MID, READ, mean, median, piles
from _f3_10_lab import MASS, OLD, WIDTH

from chb.figlib import FULL, figure


@figure("f3-10-lab-coins-on-a-line", size=(FULL, 1.9), kind="graph",
        alt="A line of masses from 2.4 to 3.2 grams. Seventeen dots stand between 2.42 and 2.57 grams, and three between 3.06 and 3.10 grams. The "
            "median, 2.495, lies in the heap with a short bar around it. The mean, 2.58, lies to the right of the heap.")
def coins_on_a_line(c):
    def x(v):
        return 15 * (v - 2.4)
    c.segment((x(2.38), 0), (x(3.2), 0), width=0.6)
    for k in range(9):
        t = 2.4 + 0.1 * k
        c.tick((x(t), 0))
        c.label((x(t), 0), f"{t:.1f}", pos="below", size="footnotesize", tick=True)
    for v, k in piles(MASS):
        c.point((x(v), 0.16 + 0.27 * k), color=FAR if v in OLD else READ, r=2.8)
    m, a = median(MASS), mean(MASS)
    c.segment((x(m - WIDTH), 1.35), (x(m + WIDTH), 1.35), color=MID, width=2.2)
    c.segment((x(m), 1.2), (x(m), 1.5), color=MID, width=1.2)
    c.text((x(m), 1.5), "median", pos="above", color=MID, gap=3)
    c.arrow((x(a), 1.35), (x(a), 0.1), color=FAR, width=1.0)
    c.text((x(a), 1.4), "mean", pos="right", color=FAR, gap=3)
    c.text((x(2.8), -0.95), "mass of a coin, in g", pos="center", gap=0)
