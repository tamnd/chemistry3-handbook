"""S15, Chapter 12, fig:sig-spread-of-ten-readings. Ten invented losses with their mean and their spread."""

from _s15 import MARK, STRUT, page
from _s15_12 import SAID, SEEN, band, gas, line

from chb.figlib import FULL, figure

LOSSES = (2.41, 2.47, 2.49, 2.45, 2.52, 2.44, 2.48, 2.50, 2.46, 2.48)
MEAN = sum(LOSSES) / 10
assert f"{MEAN:.3f}" == "2.470" and f"{gas(5.0):.2f}" == "2.62"


@figure("s15-12-spread-of-ten-readings", size=(FULL, 1.55), kind="graph",
        alt=("A line from 2.35 g to 2.65 g with ten dots from 2.41 to 2.52, two of them at 2.48. A band goes from 2.41 to 2.52, a thick line "
             "stands at the mean, 2.47, and a dashed line at 2.62, the mass from the sum."))
def draw(c):
    page(c, FULL, 1.55)
    x = line(c, 0.9, 12.3, 0.85, 2.35, 2.65, (2.35, 2.40, 2.45, 2.50, 2.55, 2.60, 2.65))
    band(c, x(min(LOSSES)), x(max(LOSSES)), 1.5, SEEN, 1.0)
    for k, m in enumerate(LOSSES):
        c.circle((x(m), 1.25 + 0.36 * LOSSES[:k].count(m)), 0.1, color=SEEN, fill=SEEN, width=0.4)
    c.segment((x(MEAN), 1.42), (x(MEAN), 2.6), width=1.6)
    c.text((x(MEAN), 2.95), STRUT + "mean, 2.47")
    c.segment((x(2.62), 0.85), (x(2.62), 2.6), color=SAID, width=1.4, dash="dashed")
    c.text((x(2.62), 2.95), STRUT + "from the sum, 2.62")
    c.arrow((x(2.525), 2.2), (x(2.615), 2.2), color=MARK, width=0.9, both=True)
    c.text((x(2.57), 1.85), STRUT + "no class is near")
