"""T1, Chapter 1. The mill with four threads. Each band is as wide as its tonnes, for 100 tonnes of cane."""

from _t1 import MARK, page, tint, words
from _t1_mill import MILL, THREADS, WAYS, bands, boxes

from chb.figlib import FULL, figure

H = 3.6
SCALE = 0.0062                       # centimetres for one tonne
NAME = {1: (0.05, 6.15, "right", "cane 100"), 4: (7.05, 4.1, "right", "water 20"), 5: (8.35, 8.15, "left", "pressed fibre 29"),
        6: (8.12, 6.15, "center", "91"), 7: (9.5, 4.1, "right", "mud 4"), 8: (10.63, 6.15, "center", "87"),
        9: (12.35, 7.8, "center", "steam 65"), 10: (6.0, 3.7, "center", "syrup 22"), 11: (2.45, 0.45, "right", "steam 6.8"),
        12: (4.3, 2.05, "center", "26.2"), 13: (4.45, 2.5, "center", "back 11"), 14: (6.15, 0.45, "right", "molasses 4"),
        15: (7.65, 2.05, "center", "11.2"), 16: (9.45, 2.8, "right", "steam 0.2"), 17: (11.7, 1.7, "right", "sugar 11")}
LEGEND = (("water", "water"), ("sugar", "sugar"), ("fibre", "fibre"), ("other", "dirt and the rest"))


@figure("t1-01-mill-with-colours", size=(FULL, H), kind="drawing",
        alt="The sheet of the mill with coloured bands in the place of arrows. Cane brings 100 tonnes: a wide blue band of water and thin bands of sugar, fibre and dirt. Water 20 comes in at the press. Pressed fibre 29 goes to the box burn. Mud 4 leaves at the box clean. The wide blue band leaves as steam 65 at the box boil down, and a thin band, syrup 22, goes on. At the end 11 tonnes of sugar are left, and 4 tonnes of molasses leave at the box spin.")
def way(c):
    page(c, FULL, H)
    for n, pts in WAYS.items():
        bands(c, n, SCALE)
        # the way of the stream: a small dark tip at its end
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        d = abs(x1 - x0) + abs(y1 - y0)
        u = ((x1 - x0) / d, (y1 - y0) / d)
        r = max(MILL.total(n) * SCALE / 2, 0.05) + 0.03
        c.path([(x1, y1), (x1 - 0.17 * u[0] - r * u[1], y1 - 0.17 * u[1] + r * u[0]),
                (x1 - 0.17 * u[0] + r * u[1], y1 - 0.17 * u[1] - r * u[0])], closed=True, color=None, fill="ink", layer=MARK)
    for x, y, pos, t in NAME.values():
        words(c, x, y, t, pos=pos)
    boxes(c)
    for k, (sub, t) in enumerate(LEGEND):
        y = 8.75 - 0.45 * k
        c.path([(0.1, y - 0.12), (0.6, y - 0.12), (0.6, y + 0.12), (0.1, y + 0.12)], closed=True, color=THREADS[sub], width=0.3,
               fill=tint(THREADS[sub], 0.35))
        words(c, 0.7, y, t, pos="right")
