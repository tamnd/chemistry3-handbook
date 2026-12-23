"""S15, Chapter 12, fig:sig-two-bands-meet. The still of the moving figure two-bands-meet, for the half widths 0.01, 0.10 and 0.50 g."""

from _s15 import STRUT, page
from _s15_12 import SAID, SEEN, band, gas, line

from chb.figlib import FULL, figure

LOW, HIGH = gas(4.95), gas(5.05)
assert 2.51 < LOW < 2.60 < HIGH


@figure("s15-12-two-bands-meet", size=(FULL, 1.95), kind="graph",
        alt=("A prediction band from 2.59 g to 2.65 g on top, with two dashed lines down from its ends. Under it three results of 2.50 g. "
             "With a half width of 0.01 the band stays apart. With 0.10 it meets the prediction. With 0.50 it goes from 2.0 to 3.0, meets "
             "it, and tells little."))
def draw(c):
    page(c, FULL, 1.95)
    x = line(c, 3.2, 10.1, 0.75, 2.0, 3.0, (2.0, 2.2, 2.4, 2.6, 2.8, 3.0), digits=1)
    for v in (LOW, HIGH):
        c.segment((x(v), 0.75), (x(v), 4.4), color=SAID, width=0.6, dash="dashed")
    band(c, x(LOW), x(HIGH), 4.4, SAID, 0.42)
    c.text((0.2, 4.4), STRUT + "prediction", pos="right")
    for k, (half, words) in enumerate(((0.01, "apart"), (0.10, "they meet"), (0.50, "meet, too wide"))):
        y = 3.45 - 0.9 * k
        band(c, x(2.5 - half), x(2.5 + half), y, SEEN, 0.42, x(2.5))
        c.text((0.2, y), STRUT + rf"2.50 $\pm$ {half:.2f} g", pos="right")
        c.text((10.9, y), STRUT + words, pos="right")
