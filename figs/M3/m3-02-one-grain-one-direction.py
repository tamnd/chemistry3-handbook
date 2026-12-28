"""M3, Chapter 2, Section 2.2. The same cube of iron in three grains."""

# names
from _m3 import page, says
from _m3_02 import iron
from _micro import cells, grains, rows

from chb.figlib import BACK, FULL, figure
# end

H = 2.15


@figure("m3-02-one-grain-one-direction", size=(FULL, H), kind="drawing",
        alt="Three grains side by side with thin lines for the rows of atoms. In each grain stands the cube of iron with nine atoms. It is the same cube, turned in another way in each grain.")
def draw(c):
    page(c, FULL, H)
    polys = cells([(2.0, 2.4), (6.5, 1.9), (10.9, 2.6)], 12.8, 4.3)
    grains(c, polys, 0.33, 0.85, fill=lambda i: ("#E1E4E9", "#CDD2D9", "#EBEDF0")[i], width=1.6, layer=BACK)
    for p, g, x, y in zip(polys, (-8, 32, 63), (2.35, 6.75, 11.05), (3.0, 3.0, 3.0), strict=True):
        rows(c, p, 0.33, 0.85, g, 0.2, color="#A7AFBA")
        iron(c, x, y, 1.75, (16, -24, g))
    says(c, 13.35, 0.3, "drawn, the cube is far too large for the grain")
