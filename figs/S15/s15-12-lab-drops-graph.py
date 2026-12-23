"""S15, Chapter 12, fig:sig-lab-drops-graph. The invented run and the band for one drop."""

from _s15 import STRUT, page
from _s15_12 import SEEN, band, line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DROPS, SHOWN = (1, 10, 50, 100), (0.05, 0.48, 2.43, 4.87)


@figure("s15-12-lab-drops-graph", size=(FULL, 2.3), kind="graph",
        alt=("Left: a graph of the display in grams against the number of drops, with dots at 1, 10, 50 and 100 drops and 0.05, 0.48, 2.43 "
             "and 4.87 g, near a line through zero. Right: the band for one drop is wide for 1 drop, from 0.04 to 0.06 g, about ten times "
             "narrower for 10 drops, and a thin line for 50 and 100 drops."))
def draw(c):
    page(c, FULL, 2.3)
    f = ph.Frame(c, (0, 110), (0, 5.5), box=(1.1, 0.95, 6.1, 5.0))
    f.axes("", "", "", "", xticks=(0, 50, 100), yticks=(0, 1, 2, 3, 4, 5))
    f.curve(lambda n: SHOWN[-1] / 100 * n, 0, 105)
    for n, m in zip(DROPS, SHOWN, strict=True):
        c.circle(f(n, m), 0.09, color=SEEN, fill=SEEN, width=0.4)
    c.text((3.6, 0.2), STRUT + "number of drops")
    c.text((1.4, 5.35), STRUT + "display, g", pos="right")
    x = line(c, 8.6, 12.4, 0.95, 0.035, 0.065, (0.04, 0.05, 0.06))
    for k, (n, m) in enumerate(zip(DROPS, SHOWN, strict=True)):
        y = 4.45 - 0.9 * k
        c.text((8.1, y), STRUT + str(n), pos="left")
        band(c, x((m - 0.01) / n), x((m + 0.01) / n), y, SEEN, 0.46)
    c.text((7.9, 5.2), STRUT + "drops")
    c.text((10.6, 5.2), STRUT + "one drop, g")
