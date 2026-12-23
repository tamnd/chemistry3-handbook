"""S15, Chapter 12, fig:sig-bands-of-three-scales. A loss of 2.62 g on scales with steps of 0.01 g, 0.1 g and 1 g."""

from _s15 import GREY, STRUT, page
from _s15_12 import SEEN, band, line

from chb.figlib import FULL, figure


@figure("s15-12-bands-of-three-scales", size=(FULL, 1.65), kind="graph",
        alt=("Three bands over a line from 1.5 g to 4.5 g, with a dashed line at 2.62 g. The scale with steps of 0.01 g gives a thin band at "
             "2.62. The one with 0.1 g gives a band from 2.5 to 2.7. The one with 1 g gives a band from 2 to 4."))
def draw(c):
    page(c, FULL, 1.65)
    x = line(c, 4.4, 12.3, 0.8, 1.5, 4.5, (1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5), digits=1)
    c.segment((x(2.62), 0.8), (x(2.62), 4.05), color=GREY, width=0.9, dash="dashed")
    for k, (words, value, half, shown) in enumerate((("steps of 0.01 g", 2.62, 0.01, r"2.62 $\pm$ 0.01"), ("steps of 0.1 g", 2.6, 0.1, r"2.6 $\pm$ 0.1"), ("steps of 1 g", 3.0, 1.0, r"3 $\pm$ 1"))):
        y = 3.6 - 0.95 * k
        c.text((0.3, y), STRUT + words, pos="right")
        band(c, x(value - half), x(value + half), y, SEEN, 0.42)
        c.text((x(value + half) + 0.1, y), STRUT + shown, pos="right")
