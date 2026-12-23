"""E1, Chapter 6, fig:pan-scale. The skin as a sheet of paper on a tower of metal.

3 mm of metal over 4 nm of oxide is 750,000. A sheet of 0.1 mm then lies on a tower of 75 m, which is 25 storeys of 3 m.
"""

from _e1 import page
from _e1_06 import CHROME, IRON, quad, tint

from chb.figlib import FILL, FULL, figure


@figure("e1-06-skin-to-scale", size=(0.9 * FULL, 2.9), kind="drawing",
        alt="A tower of 25 storeys, 75 m high, stands for the metal of the pan. On its roof lies a purple line with the words: the skin, one "
            "sheet of paper of 0.1 mm. Beside the tower stand a house, a tree and a person, all small.")
def scale(c):
    page(c, 0.9 * FULL, 2.9)
    m = 6.2 / 75                                                                      # centimetres for one metre
    c.segment((0.3, 0.35), (11.6, 0.35), color="mutedtext", width=1.0)
    x0, x1, y0 = 3.6, 5.6, 0.35
    quad(c, x0, y0, x1, y0 + 75 * m, color=IRON, fill=tint(IRON, 0.7), width=0.9, layer=FILL)
    for k in range(1, 25):
        c.segment((x0, y0 + 3 * k * m), (x1, y0 + 3 * k * m), color=IRON, width=0.5)
    c.segment((x0, y0 + 75 * m + 0.02), (x1, y0 + 75 * m + 0.02), color=CHROME, width=1.6)
    c.arrow((3.1, y0), (3.1, y0 + 75 * m), color="mutedtext", width=0.8)
    c.arrow((3.1, y0 + 75 * m), (3.1, y0), color="mutedtext", width=0.8)
    c.text((3.0, 3.6), "75 m", pos="left")
    c.text((3.0, 3.18), "25 storeys", pos="left")
    c.segment((5.7, y0 + 75 * m + 0.02), (6.5, 6.2), color=CHROME, width=0.7)
    c.text((6.55, 6.2), "the skin: one sheet of paper, 0.1 mm", pos="right")
    c.segment((5.65, 3.4), (6.5, 3.4), color=IRON, width=0.7)
    c.text((6.55, 3.4), "the metal of the pan", pos="right")
    h = 7.0
    quad(c, h, y0, h + 9 * m, y0 + 6 * m, color="mutedtext", fill=tint("#B45309", 0.75), width=0.7, layer=FILL)
    c.path([(h - 0.08, y0 + 6 * m), (h + 4.5 * m, y0 + 9.5 * m), (h + 9 * m + 0.08, y0 + 6 * m)], closed=True, color="mutedtext", fill=tint("#B45309", 0.4), width=0.7, layer=FILL)
    c.segment((8.9, y0), (8.9, y0 + 6 * m), color="#7C4A1E", width=1.6)
    c.circle((8.9, y0 + 9 * m), 4 * m, color="#3F7A3A", fill=tint("#3F7A3A", 0.6), width=0.7, layer=FILL)
    c.segment((9.8, y0), (9.8, y0 + 1.5 * m), color="ink", width=1.6)
    c.circle((9.8, y0 + 1.75 * m), 0.35 * m, color="ink", fill="ink", width=0.3)
    c.text((h + 4.5 * m, 0.1), "house", pos="center")
    c.text((8.9, 0.1), "tree", pos="center")
    c.text((9.95, 0.1), "person", pos="center")
