"""O1, Chapter 7, fig:hil-error-intermediate. The cation on the top (wrong) and the cation in its own valley (right)."""

from _o1_07 import HILL, WARM, page, way

from _o1 import cross, hook
from chb.figlib import FULL, figure

CATION = r"\mathrm{(CH_3)_3C^+}"


@figure("o1-07-error-intermediate", size=(FULL, 2.2), kind="drawing",
        alt="Two profiles. At the left the name of the cation stands on the top of one hill, with the mark for wrong. At the right there are two passes, and the name of the "
            "cation stands under the small valley between them, with the mark for right.")
def error(c):
    page(c, FULL, 2.2)
    way(c, (1.4, 3.3, 5.3), (1.0, 4.1, 0.6), half=0.7, colour=WARM)
    c.label((3.3, 4.1), CATION, pos="above", gap=4)
    way(c, (8.1, 9.6, 10.5, 11.4, 12.7), (1.0, 4.4, 3.2, 4.2, 0.6), half=0.55, colour=HILL)
    c.label((10.5, 3.2), CATION, pos="below", gap=4)
    cross(c, 0.8, 4.6)
    hook(c, 7.5, 4.6)
    c.text((3.3, 0.15), "no place to stay", pos="center", color=WARM)
    c.text((10.5, 0.15), "a floor under it, and two passes", pos="center", color=HILL)
