"""T4, Chapter 14, fig:rtk-turn-the-layers. The five layers once more: one of them has lost a hole, and the line ends there. The moving picture is interactive/rtk-turn-the-layers."""

from _t4_14 import BACK, ENERGY, FULL, GONE, MARK, RIGHT, arrow, cross, figure, house, layer, page, words


@figure("t4-14-turn-the-layers", size=(FULL, 2.7), kind="drawing",
        alt="The five slices again in two rows. In the upper row the line finds a hole in each slice and arrives at the house. In the lower row the hole of the third slice is closed. The line ends there, although the holes of the other four are still open.")
def views(c):
    page(c, FULL, 2.7)
    for top, closed in ((3.75, None), (0.55, 2)):
        y = top + 0.18 + 0.5 * 2.0
        for i in range(5):
            x = 2.6 + 1.75 * i
            if closed is not None and i > closed:
                pass
            layer(c, x, () if i == closed else (0.5,), top, top + 2.0, colour=GONE if i == closed else RIGHT, slant=0.5, w=0.13)
        stops = [0.95] + [2.6 + 1.75 * i for i in range(5)]
        last = 5 if closed is None else closed + 1
        for i in range(last):
            a = stops[i] + (0.25 if i else 0)
            c.segment((a, y), (stops[i + 1], y), color=ENERGY, width=1.8, layer=BACK)
        if closed is None:
            c.path([(stops[5] + 0.25, y), (12.2, y)], color=ENERGY, width=1.8, arrow="->", layer=MARK)
            words(c, 1.1, y + 0.75, ["five", "holes"], colour=ENERGY)
        else:
            cross(c, stops[closed + 1] - 0.05, y, 0.15)
            words(c, 1.1, y + 0.75, ["one", "closed"], colour=GONE)
        house(c, 12.7, y - 0.4, 0.8)
