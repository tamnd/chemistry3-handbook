"""S13, Chapter 3, fig:zed-count-row. The plus of six nuclei, one more in each step."""

from _s13 import nucleus, page
from _s13_03 import NAMES

from chb.figlib import FULL, figure


@figure("s13-03-count-the-plus-row", size=(FULL, 1.3), kind="particles",
        alt=("Six nuclei in a row. Hydrogen has 1 plus, helium 2, lithium 3, beryllium 4, boron 5 and carbon 6. An arrow with plus 1 "
             "leads from each to the next."))
def plus_row(c):
    page(c, FULL, 1.3)
    for z in range(1, 7):
        x = 1.25 + 2.19 * (z - 1)
        heap = nucleus(c, x, 2.0, z, 0, 0.21)
        c.text((x, 0.95), str(z), pos="center")
        c.text((x, 0.4), NAMES[z - 1], pos="center", size="footnotesize", color="mutedtext")
        if z < 6:
            c.arrow((x + heap + 0.18, 2.0), (x + 1.55, 2.0), color="muted", width=0.9)
            c.text((x + 1.1, 2.55), "+1", pos="center", size="footnotesize")
