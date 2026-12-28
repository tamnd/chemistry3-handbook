"""M3, Chapter 1, Section 3. The four corners, filled in for one steel."""

# names
from _m3 import METAL, arrow, page, says, words
from _m3_01 import corners

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("m3-01-four-corners", size=(FULL, H), kind="map",
        alt="Four cards as the corners of a figure, joined by lines. Process below, structure on the left, property on the right, performance at the top. Arrows lead from process to structure, to property and to performance.")
def draw(c):
    page(c, FULL, H)
    x, y, a, b = 6.7, 4.0, 4.6, 2.6
    corners(c, x, y, a, b, {"process": ("one melt, heated and", "cooled in two ways"), "structure": ("hard grains: small and", "close, or coarse"),
                            "property": ("breaks at 1427", "or at 896 MPa"), "performance": ("does the part hold,", "in use and over time?")}, w=4.1, h=1.5, colour=METAL)
    arrow(c, x - 2.15, y - b + 0.45, x - a - 0.1, y - 0.85, colour="#B45309")
    arrow(c, x - a + 2.15, y, x + a - 2.15, y, colour="#B45309")
    arrow(c, x + a + 0.1, y + 0.85, x + 2.15, y + b - 0.45, colour="#B45309")
    words(c, x - 4.4, y - 1.85, "makes", colour="mutedtext")
    words(c, x, y + 0.27, "gives", colour="mutedtext")
    words(c, x + 4.6, y + 1.85, "decides", colour="mutedtext")
    says(c, 13.35, 0.25, "drawn, numbers of the report of 1963")
