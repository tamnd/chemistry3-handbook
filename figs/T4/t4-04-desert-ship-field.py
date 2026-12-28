"""T4, Chapter 4, Section 1. The way of saltpetre round Cape Horn before 1914."""

import importlib.util
import os

from _t4_04 import FULL, GONE, MASS, ROOT, figure, page, says, words

H = 3.2
# the outline of the land from Natural Earth, cut as in the figures of F6
_spec = importlib.util.spec_from_file_location("_f6", os.path.join(ROOT, "figs/F6/_f6.py"))
_f6 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_f6)
WAY = ((-70.4, -20.2), (-76, -30), (-79, -45), (-75, -55), (-67, -57.2), (-58, -52), (-45, -38), (-32, -20), (-29, 0), (-30, 20), (-22, 38), (-10, 48), (-3, 49.8), (2, 51.3), (5, 53.8), (8.5, 54))


@figure("t4-04-desert-ship-field", size=(FULL, H), kind="map",
        alt="A map of the Atlantic Ocean with South America, Africa and Europe. A line begins at the desert coast of northern Chile, goes south round Cape Horn, then north through the whole Atlantic to the mouth of the Elbe in Germany.")
def way(c):
    page(c, FULL, H)
    at, _ = _f6.land(c, 0.3, 0.3, 8.4, (-100, 35, -60, 62))
    c.path([at(*p) for p in WAY], color=MASS, width=1.8, arrow="->", smooth=True)
    x, y = at(-70, -20.2)
    c.circle((x, y), 0.09, color=GONE, fill=GONE)
    words(c, 8.95, 6.9, "1  A desert in Chile", pos="right", colour=GONE)
    words(c, 8.95, 6.45, "saltpetre is dug and washed", pos="right")
    words(c, 8.95, 5.35, "2  Round Cape Horn", pos="right", colour=MASS)
    words(c, 8.95, 4.9, "months on a sailing ship", pos="right")
    words(c, 8.95, 3.8, "3  A field in Europe", pos="right", colour="#15803D")
    words(c, 8.95, 3.35, "wheat eats the nitrate", pos="right")
    words(c, x - 0.14, y + 0.05, "1", pos="left", colour=GONE)
    words(c, *at(-83, -52), "2", colour=MASS)
    words(c, *at(14, 51), "3", colour="#15803D")
    says(c, 13.3, 0.35, "drawn by hand")
