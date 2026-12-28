"""M3, Chapter 2, Section 2.4. Porosity against density for alumina."""

# names
from _m3 import CERAMIC, curve, page, plot, ring, says, words

from chb.figlib import FULL, LABEL, figure
# end

H = 2.4


@figure("m3-02-density-to-pores", size=(FULL, H), kind="graph",
        alt="A straight line falls from a porosity of 100 percent at density zero to zero at 3.987 grams per cubic centimetre. An open ring stands at 3.60 and 9.7 percent.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.4, 12.4, 5.0), (0, 4.2), (0, 100), (0, 1, 2, 3, 4), (0, 25, 50, 75, 100), "density in g/cm³", "porosity in percent", grid=True)
    curve(c, at, lambda r: 100 * (1 - r / 3.987), 0, 3.987, CERAMIC, 2.2, layer=LABEL)
    x, y = at(3.60, 9.7)
    ring(c, x, y, CERAMIC, 0.12)
    c.segment((x - 0.05, y + 0.15), (x - 0.3, y + 0.95), color=CERAMIC, width=0.8)
    words(c, x - 0.35, y + 1.2, ["the plate: 3.60 g/cm³,", "9.7 percent pores"], pos="left")
    words(c, 12.45, at(3.987, 0)[1] + 0.35, "full: 3.987", pos="above") if False else None
    says(c, 13.35, 0.2, "computed, full alumina has 3.987 g/cm³")
