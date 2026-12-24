"""S15, Chapter 12, fig:sig-percents-add. The percents of the mass and of the volume, end to end."""

from _s15 import STRUT, page
from _s15_12 import SAID, SEEN, band, line

from chb.figlib import FULL, figure

MASS, VOLUME = 0.05 / 24.0 * 100, 0.1 / 8.9 * 100
assert f"{MASS:.1f} {VOLUME:.1f} {MASS + VOLUME:.1f}" == "0.2 1.1 1.3"


@figure("s15-12-percents-add", size=(FULL, 1.45), kind="graph",
        alt=("Three rows over a line from 0 to 1.4 percent. The mass has a bar of 0.2 percent. The volume has a bar of 1.1 percent. In the "
             "third row, the density, the two bars lie end to end and reach 1.3 percent."))
def draw(c):
    page(c, FULL, 1.45)
    x = line(c, 3.1, 11.4, 0.75, 0.0, 1.4, (0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), digits=1, unit="percent")
    for y, words in ((3.2, "mass"), (2.4, "volume"), (1.45, "density")):
        c.text((0.3, y), STRUT + words, pos="right")
    band(c, x(0), x(MASS), 3.2, SAID, 0.46)
    c.text((x(MASS) + 0.1, 3.2), STRUT + "0.05 g in 24.0 g", pos="right")
    band(c, x(0), x(VOLUME), 2.4, SEEN, 0.46)
    c.text((x(VOLUME) + 0.1, 2.4), STRUT + "0.1 mL in 8.9 mL", pos="right")
    band(c, x(0), x(MASS), 1.45, SAID, 0.46)
    band(c, x(MASS), x(MASS + VOLUME), 1.45, SEEN, 0.46)
    c.text((x(MASS + VOLUME) + 0.1, 1.45), STRUT + "1.3 percent", pos="right")
