"""S13, Chapter 11, fig:fam-lab-straight-line. What the graph of the home lab can look like: numbers from a program, not from a person."""

import random

from _s13 import page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DROP, STRENGTH = 0.05, 0.02                         # mL for each drop (a guess), and g of iodine in 1 mL of tincture
IODINE = 15 * DROP * STRENGTH * 1000 / 30           # mg in each mL of the 30 mL bowl
EACH = 253.81 / 176.12 / IODINE                     # mL of iodine water for 1 mg of vitamin C
assert abs(EACH - 2.88) < 0.01
dice = random.Random(11)
POINTS = [(v, round(EACH * v + dice.uniform(-0.3, 0.3), 1)) for v in (0.5, 1.0, 1.5, 2.0)]


@figure("s13-11-lab-straight-line", size=(FULL, 2.7), kind="graph",
        alt="A graph with vitamin water from 0 to 2 millilitres across and iodine water from 0 to 7 millilitres up. A straight line goes through zero and rises 2.9 millilitres for each millilitre of vitamin water. Four points made "
            "by a program lie close to the line.")
def line(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (0, 2.3), (0, 7), box=(1.6, 1.2, 9.6, 6.3))
    f.axes(r"\text{vitamin water}", r"\text{iodine water}", r"\text{mL}", r"\text{mL}", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 2, 4, 6), grid=True)
    c.path([f(0, 0), f(2.2, 2.2 * EACH)], color="accent", width=1.6)
    for x, y in POINTS:
        c.circle(f(x, y), 0.09, color="#B45309", fill="#B45309", width=0.5)
    c.text((10.1, 4.9), "The points are made", pos="right", gap=0, size="footnotesize")
    c.text((10.1, 4.5), "by a program.", pos="right", gap=0, size="footnotesize")
    c.text((10.1, 3.8), "Yours come from", pos="right", gap=0, size="footnotesize")
    c.text((10.1, 3.4), "your own cups.", pos="right", gap=0, size="footnotesize")


if __name__ == "__main__":
    print(EACH, POINTS)
