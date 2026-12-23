"""S15, Chapter 6, fig:lou-road-across. The maps of two substances, with one bridge at the moles and none at the grams."""

from _s15 import COUNTS, GREY, MARK, box, link, page
from _s15_06 import cross

from chb.figlib import FULL, figure


@figure("s15-06-road-across", size=(FULL, 2.2), kind="map",
        alt="Left the substance that you have, right the substance that you want. On each side grams stand on top and moles under them. An arrow goes from the grams down to the moles, divided by M. "
            "A bridge goes across from moles to moles, with the ratio of the coefficients. An arrow goes up to the grams, times M. Between the grams there is a dashed line with a cross: no bridge.")
def f(c):
    page(c, FULL, 2.2)
    gram = [box(c, x, 4.0, 3.0, 0.95, [w], GREY) for x, w in ((2.2, "grams"), (11.3, "grams"))]
    mole = [box(c, x, 1.1, 3.0, 0.95, [w], MARK, strong=True) for x, w in ((2.2, "moles"), (11.3, "moles"))]
    c.text((2.2, 5.0), "the substance you have")
    c.text((11.3, 5.0), "the substance you want")
    link(c, gram[0], mole[0], "")
    link(c, mole[1], gram[1], "")
    link(c, mole[0], mole[1], "", colour=COUNTS)
    c.label((2.4, 2.55), r"{\div}\,M", pos="right", color=MARK)
    c.label((11.5, 2.55), r"{\times}\,M", pos="right", color=MARK)
    c.text((6.75, 1.5), r"$\times$ ratio of the coefficients", color=COUNTS)
    c.text((6.75, 0.7), "the bridge", color="mutedtext")
    c.segment((3.8, 4.0), (9.7, 4.0), color="muted", width=1.0, dash="dashed")
    cross(c, 6.75, 4.0, 0.2)
    c.text((6.75, 3.45), "no bridge", color="#B91C1C")
