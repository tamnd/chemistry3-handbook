"""T2, Chapter 10, fig:abx-error-no-air-no-gas. The gas in a litre of water under carbon dioxide and under air of the same pressure."""

from _t2 import BACK, GREY, MAIN, MARK, MOLECULES, MOMENTUM, WATER, page, tint, words
from _t2_10 import henry, random, rect

from chb.figlib import FULL, figure

H = henry()
air = 0.21 * H["oxygen"] + 0.79 * H["nitrogen"]
N = round(H["carbon dioxide"] / air)
assert N == 44 and round(H["carbon dioxide"] / H["oxygen"]) == 26 and H["carbon dioxide"] / H["nitrogen"] > 50


def bottle(c, x, y):
    side = [(0.0, 0.0), (0.0, 4.0), (0.95, 5.0), (0.95, 5.7), (2.05, 5.7), (2.05, 5.0), (3.0, 4.0), (3.0, 0.0)]
    c.polygon([(x, y), (x, y + 3.8), (x + 3.0, y + 3.8), (x + 3.0, y)], fill=tint(WATER, 0.76), color=None, width=0.0, layer=BACK)
    c.polygon([(x + a, y + b) for a, b in side], fill=None, color="ink", width=1.5, layer=MAIN)
    rect(c, x + 0.85, y + 5.7, x + 2.15, y + 6.05, colour="ink", fill=GREY, k=0.6)


@figure("t2-10-error-no-air-no-gas", size=(FULL, 2.9), kind="drawing",
        alt="Two bottles. In the bottle with carbon dioxide the water has 44 small squares, and in the bottle with air it has one.")
def views(c):
    page(c, FULL, 2.9)
    rng = random.Random(3)
    bottle(c, 1.7, 0.9)
    bottle(c, 8.6, 0.9)
    for k in range(N):
        x, y = 1.95 + 0.34 * (k % 8) + 0.02, 1.15 + 0.42 * (k // 8)
        rect(c, x, y, x + 0.2, y + 0.2, colour=MOLECULES, fill=MOLECULES, k=0.0, width=0.3, layer=MARK)
    rect(c, 10.0, 2.4, 10.2, 2.6, colour=MOMENTUM, fill=MOMENTUM, k=0.0, width=0.3, layer=MARK)
    words(c, 4.95, 5.6, ["carbon", "dioxide"], pos="right", colour=MOLECULES)
    words(c, 4.95, 2.6, "44 squares", pos="right", colour=MOLECULES)
    words(c, 11.85, 5.6, "air", pos="right", colour=MOMENTUM)
    words(c, 11.85, 2.6, "1 square", pos="right", colour=MOMENTUM)
