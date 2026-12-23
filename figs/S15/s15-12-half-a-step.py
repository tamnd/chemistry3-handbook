"""S15, Chapter 12, fig:sig-half-a-step. All masses from 4.95 g to 5.05 g give the display 5.0 g."""

from _s15 import MARK, STRUT, page, pocket_scale
from _s15_12 import SEEN, band, line

from chb.figlib import FULL, figure

MASSES = (4.96, 5.01, 5.04)
assert {f"{m:.1f}" for m in MASSES} == {"5.0"}


@figure("s15-12-half-a-step", size=(FULL, 1.75), kind="drawing",
        alt=("A line from 4.90 g to 5.10 g with a band from 4.95 to 5.05. Three dots in the band, near 4.96, 5.01 and 5.04, have arrows to "
             "one pocket scale over them. It shows 5.0 g."))
def draw(c):
    page(c, FULL, 1.75)
    x = line(c, 1.3, 11.9, 0.85, 4.90, 5.10, (4.90, 4.95, 5.00, 5.05, 5.10))
    band(c, x(4.95), x(5.05), 1.15, SEEN, 0.5)
    pocket_scale(c, x(5.0), 3.25, "5.0 g", w=3.0)
    for m, to in zip(MASSES, (-0.9, 0.1, 0.9), strict=True):
        c.circle((x(m), 1.15), 0.1, color="ink", fill="ink", width=0.4)
        c.arrow((x(m), 1.35), (x(5.0) + to, 3.15), color=MARK, width=0.9)
    c.text((x(4.90), 1.3), STRUT + "shown as 4.9")
    c.text((x(5.10), 1.3), STRUT + "shown as 5.1")
