"""P5, Chapter 11, fig:pes-hcl. The first band of hydrogen chloride."""

from _p5 import LOST, STRUT, page, says
from _p5_11 import Axis, bars

from chb.figlib import FULL, figure

FIRST, PAIR, STEP, MEAN = 12.748, 0.080, 0.318, 0.066


@figure("p5-11-hydrogen-chloride-two-lines", size=(FULL, 2.2), kind="spectrum",
        alt="Two equally tall lines at 12.75 and 12.83 electronvolts. At a distance of 0.318 electronvolts after each of them stands a very small line.")
def two(c):
    page(c, FULL, 2.2)
    ax = Axis(c, 0.9, 12.6, 1.25, 12.6, 13.4, [12.6 + 0.2 * k for k in range(5)], 1, "price in eV")
    bars(c, ax, [(FIRST, 1), (FIRST + PAIR, 1), (FIRST + STEP, MEAN), (FIRST + PAIR + STEP, MEAN)], 3.0, width=2.4)
    c.text((ax(FIRST) - 0.1, 4.3), "12.75", pos="above", color=LOST)
    c.text((ax(FIRST + PAIR) + 0.1, 4.3), "12.83", pos="above", color=LOST)
    c.arrow((ax(FIRST + PAIR), 2.4), (ax(FIRST + PAIR + STEP), 2.4), color=LOST, width=0.9, both=True)
    c.text((ax(FIRST + PAIR + STEP / 2), 2.45), STRUT + "one step, 0.318 eV", pos="above")
    c.text((ax(FIRST + PAIR + STEP) + 0.2, 1.6), STRUT + r"7 \% of the tall line", pos="right", color="mutedtext")
    says(c, 13.35, 5.25, "calculated with the simple sum")
