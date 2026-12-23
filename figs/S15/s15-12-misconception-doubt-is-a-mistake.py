"""S15, Chapter 12, fig:sig-misconception-doubt-is-a-mistake. Two reports about one cup, one with a band and one without a doubt."""

from _s15 import GREY, STRUT, page
from _s15_12 import SEEN, band, line

from chb.figlib import FULL, figure

TRUE = 2.47
assert 2.4 < TRUE < 2.6


@figure("s15-12-misconception-doubt-is-a-mistake", size=(FULL, 1.35), kind="graph",
        alt=("A line from 2.3 g to 2.7 g with a dashed line at the true loss, 2.47 g. The report of Lan is a band from 2.4 to 2.6, and it "
             "holds the true loss. The report of Minh is one point at 2.62, and it does not."))
def draw(c):
    page(c, FULL, 1.35)
    x = line(c, 3.9, 11.9, 0.75, 2.3, 2.7, (2.3, 2.4, 2.5, 2.6, 2.7), digits=1)
    c.segment((x(TRUE), 0.75), (x(TRUE), 2.95), color=GREY, width=1.2, dash="dashed")
    c.text((x(TRUE), 3.2), STRUT + "true loss")
    c.text((0.2, 2.45), STRUT + r"Lan: 2.5 g $\pm$ 0.1 g", pos="right")
    band(c, x(2.4), x(2.6), 2.45, SEEN, 0.42, x(2.5))
    c.text((0.2, 1.5), STRUT + "Minh: exactly 2.62 g", pos="right")
    c.circle((x(2.62), 1.5), 0.1, color=SEEN, fill=SEEN, width=0.4)
