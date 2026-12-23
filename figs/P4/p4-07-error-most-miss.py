"""P4, Chapter 7, fig:hit-error-miss. Two gates: the energy lets 1700 of ten to the 12 meetings through, and the side 17 of these."""

from _p4_07 import FULL, INK, ONE, READY, SHAPE, crowd, label, page, share, tint

from chb.figlib import figure

H = 2.15
assert round(1e12 * share(50), -2) == 1700


@figure("p4-07-error-most-miss", size=(FULL, H), kind="drawing",
        alt="Two gates in a row. Ten to the 12 meetings come to the gate of the energy, and 1700 pass. They come to the gate of the side, and 17 pass.")
def error_most_miss(c):
    page(c, FULL, H)
    y = 2.7
    for x, h, words, col in ((4.35, 0.1, "energy", READY), (8.95, 0.2, "side", SHAPE)):
        for a, b in ((0.95, y - h), (y + h, 4.45)):
            c.polygon([(x - 0.12, a), (x + 0.12, a), (x + 0.12, b), (x - 0.12, b)], color=col, width=0.8, fill=tint(col, 0.5))
        label(c, x, 4.85, "gate of the " + words, col, "center")
    for u, v in crowd(150, (0.4, 1.0, 3.9, 4.4), 0.05, 4, 0.06):
        c.circle((u, v), 0.05, n=12, color=None, fill=ONE)
    for u, v in crowd(17, (5.0, 1.9, 8.5, 3.6), 0.05, 6, 0.2):
        c.circle((u, v), 0.05, n=12, color=None, fill=READY)
    c.circle((10.6, y), 0.07, n=16, color=None, fill=SHAPE)
    label(c, 2.15, 0.45, r"$10^{12}$ meetings", ONE, "center", size="")
    label(c, 6.65, 0.45, "1700 with enough energy", READY, "center", size="")
    label(c, 11.4, 0.45, "17 that react", SHAPE, "center", size="")
    for a, b in ((3.95, 4.95), (8.55, 9.55)):
        c.arrow((a, y), (b, y), color=INK, width=0.9)
    label(c, 6.65, 1.35, "one in 600 million", "muted", "center")
    label(c, 11.4, 1.35, "one in a hundred", "muted", "center")
