"""E3, Chapter 4, fig:egg-custard. One cup of custard three times: liquid, set, too hot. The water in the cup stays the same."""

from _e3_04 import BACK, FULL, INK, PROTEIN, WATER, figure, folded_plain, lines, net, page, tint, way, words


@figure("e3-04-too-hot-custard", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three equal cups filled to the same height. First, blue liquid with separate red balls. Second, a red net that fills the "
            "whole cup, with water in its gaps. Third, the red net has shrunk to the middle, its gaps are narrow, and clear water "
            "stands around it and above it.")
def custard(c):
    page(c, FULL, 2.7)
    for k, (one, two) in enumerate((("not warm enough:", "a liquid"), ("set: the net", "fills the cup"), ("too hot: the net", "has shrunk"))):
        x = 0.35 + 4.5 * k
        x0, y0, x1, y1 = x + 0.12, 1.7, x + 3.48, 4.9
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=tint(WATER, 0.8), layer=BACK)
        if k == 0:
            for i in range(5):
                for j in range(4):
                    folded_plain(c, x0 + 0.42 + 0.63 * i + (0.16 if j % 2 else -0.06), 2.12 + 0.78 * j + 0.1 * ((i * 7 + j) % 3 - 1), 0.19)
        if k == 1:
            net(c, (x0, y0, x1, y1), 0.5, 2.0, PROTEIN, seed=5)
        if k == 2:
            net(c, (x0 + 0.65, y0 + 0.08, x1 - 0.65, y0 + 2.2), 0.31, 2.0, PROTEIN, seed=5)
        c.path([(x, 5.7), (x + 0.1, y0 - 0.1), (x + 3.5, y0 - 0.1), (x + 3.6, 5.7)], color=INK, width=2.0)
        c.segment((x0, y1), (x1, y1), color=WATER, width=1.4)
        lines(c, x + 1.8, 1.05, (one, two), pos="center")
        if k:
            way(c, (x - 0.75, 3.3), (x - 0.12, 3.3))
    words(c, 6.7, 6.35, "the same water level in all three", color="mutedtext")
    c.segment((0.45, 4.9), (13.0, 4.9), color=WATER, width=0.6, dash="dashed", layer=BACK)
