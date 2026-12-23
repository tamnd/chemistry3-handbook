"""S15, Chapter 12, fig:sig-solution-bands. The same bands, with a tick or a cross."""

from _s15 import STRUT, page
from _s15_12 import SAID, SEEN, band, cross, line, tick

from chb.figlib import FULL, figure

RESULTS = (("A", 5.1, 0.1), ("B", 4.8, 0.1), ("C", 5.3, 0.2), ("D", 4.6, 0.5), ("E", 5.03, 0.02))
MEET = {n: v - h <= 5.05 and v + h >= 4.95 for n, v, h in RESULTS}
assert [n for n, m in MEET.items() if m] == ["A", "D", "E"]


@figure("s15-12-solution-bands", size=(FULL, 1.95), kind="graph",
        alt=("The same six bands as in the problem. A, D and E meet the band of the label and have a tick. B ends at 4.9 and C begins at "
             "5.1, and both have a cross."))
def draw(c):
    page(c, FULL, 1.95)
    x = line(c, 2.0, 11.8, 0.75, 4.0, 5.6, (4.0, 4.2, 4.4, 4.6, 4.8, 5.0, 5.2, 5.4, 5.6), digits=1)
    for v in (4.95, 5.05):
        c.segment((x(v), 0.75), (x(v), 4.45), color=SAID, width=0.6, dash="dashed")
    c.text((0.3, 4.45), STRUT + "label", pos="right")
    band(c, x(4.95), x(5.05), 4.45, SAID, 0.42)
    for k, (name, value, half) in enumerate(RESULTS):
        y = 3.85 - 0.62 * k
        c.text((0.5, y), STRUT + name, pos="right")
        (tick if MEET[name] else cross)(c, 1.45, y)
        band(c, x(value - half), x(value + half), y, SEEN, 0.4, x(value))
