"""B3, Chapter 5, fig:dmg-air-and-skin. A drawing and no measurement: the width of a bar says whether light still comes, and not how much."""

from _b3 import page
from _b3_05 import words
from chb.figlib import FULL, figure


@figure("b3-05-light-through-air-and-skin", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="Three arrows come down from the sun, for light of 260, 310 and 340 nanometres. The arrow of 260 ends in the layer of ozone. The one of 310 becomes thin in the ozone and ends in the outer layer of the skin. The one of 340 stays broad and ends deeper in the skin.")
def light_through_air_and_skin(c):
    page(c, FULL, 2.9)
    for y0, y1, ink, name in ((4.0, 5.0, "#BAE6FD", "ozone, high in the air"), (1.35, 2.15, "#F3D2B8", "outer layer of the skin"), (0.15, 1.35, "#E8B48E", "deeper skin")):
        c.polygon([(3.7, y0), (13.4, y0), (13.4, y1), (3.7, y1)], fill=ink, color=None)
        words(c, 3.5, (y0 + y1) / 2, name, "left")
    words(c, 3.5, 6.75, "light from the sun", "left")
    words(c, 3.5, 3.05, "air", "left")
    for x, nm, ink, way in ((5.4, 260, "#4C1D95", ((6.4, 1.3), (5.0, 1.3), (4.1, 0.0))),
                            (8.5, 310, "#6D28D9", ((6.4, 1.3), (5.0, 1.3), (4.0, 0.3), (2.15, 0.3), (1.45, 0.0))),
                            (11.6, 340, "#8B5CF6", ((6.4, 1.3), (5.0, 1.3), (4.0, 1.2), (2.15, 1.2), (1.35, 0.75), (0.35, 0.0)))):
        c.polygon([(x - w / 2, y) for y, w in way] + [(x + w / 2, y) for y, w in reversed(way)], fill=ink, color=None)
        words(c, x, 6.75, f"{nm} nm")
