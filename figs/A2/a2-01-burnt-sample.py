"""A2, Chapter 1, fig:clu-burnt. One sample burns, and two tubes keep the water and the carbon dioxide. The numbers of ex:clu-burnt-sample."""

from _a2 import CARBON, WRONG, page, tint
from _a2_01 import lines, words

from chb.figlib import FULL, figure

H = 2.5
SAMPLE, WATER, GAS = 0.2904, 0.2702, 0.6601
assert abs(2 * WATER / 18.015 / (GAS / 44.009) - 2) < 0.001 and abs((SAMPLE - GAS / 44.009 * 12.011 - 2 * WATER / 18.015 * 1.008) / 15.999 - 0.005) < 1e-4


@figure("a2-01-burnt-sample", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="From left to right: 0.2904 g of the liquid in a small boat burn in pure oxygen in a closed tube. The gas passes a first tube that keeps the water and becomes 0.2702 g heavier, and a "
            "second tube that keeps the carbon dioxide and becomes 0.6601 g heavier. Below: water gives H, carbon dioxide gives C, and O is the rest.")
def burnt(c):
    page(c, FULL, H)
    y, blue = 4.0, "#1D4ED8"
    c.rounded_rect(0.6, y - 0.75, 4.1, y + 0.75, 0.3, color="ink", width=1.2, fill="white")
    c.path([(1.66, y - 0.3), (3.04, y - 0.3), (2.9, y - 0.55), (1.8, y - 0.55)], color=blue, width=0.6, closed=True, fill=tint(blue, 0.8))
    c.path([(1.6, y - 0.12), (1.8, y - 0.55), (2.9, y - 0.55), (3.1, y - 0.12)], color="ink", width=1.4)
    c.path([(2.15, y - 0.2), (2.0, y + 0.08), (2.3, y + 0.55), (2.5, y + 0.28), (2.68, y + 0.05), (2.55, y - 0.2)], color="#B45309", width=1.0, closed=True, fill=tint("#F59E0B", 0.4))
    c.arrow((-0.0, y), (0.6, y), color="ink", width=1.0)
    words(c, 0.05, y + 0.38, "O$_2$", pos="right")
    lines(c, 2.35, y + 1.7, ("the sample burns", "0.2904 g"))
    for x, name, gain, ink in ((6.7, "keeps the water", "+ 0.2702 g", blue), (10.6, "keeps the CO$_2$", "+ 0.6601 g", CARBON)):
        c.rounded_rect(x - 1.25, y - 0.45, x + 1.25, y + 0.45, 0.2, color=ink, width=1.3, fill=tint(ink, 0.85))
        for i in range(7):
            for j in range(2):
                c.circle((x - 1.0 + 0.33 * i, y - 0.18 + 0.36 * j), 0.1, color=ink, width=0.6, fill="white")
        lines(c, x, y + 1.7, (name, gain), ink)
    for a, b in ((4.1, 5.45), (7.95, 9.35), (11.85, 13.0)):
        c.arrow((a, y), (b, y), color="ink", width=1.0)
    for x, t, ink in ((6.7, "30.00 mmol of H", blue), (10.6, "15.00 mmol of C", CARBON)):
        c.arrow((x, y - 0.6), (x, 1.75), color=ink, width=1.0)
        words(c, x, 1.35, t, ink)
    c.arrow((2.35, y - 0.9), (2.35, 1.75), color=WRONG, width=1.0, dash="dashed")
    words(c, 2.35, 1.35, "5.00 mmol of O", WRONG)
    words(c, 2.35, 0.85, "the rest, not weighed", "mutedtext")
    words(c, 6.7, 0.85, "two for each water", "mutedtext")
    words(c, 10.6, 0.85, "one for each CO$_2$", "mutedtext")
