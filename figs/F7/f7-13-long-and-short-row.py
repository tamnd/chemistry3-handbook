"""F7, Chapter 13, fig:wlp-long-short. The first seven lines of the row of long and short pieces."""

from _f7_13 import GOLD, TILE_A, TILE_B, page, row

from chb.figlib import FULL, figure


@figure("f7-13-long-and-short-row", size=(FULL, 2.35), kind="drawing",
        alt="Seven rows of coloured bars under each other, all beginning at the left. A long bar is yellow and a short one blue. The rows have 1, 2, 3, 5, 8, 13 and 21 pieces. Each row begins with the row above it and goes on with the row above that one.")
def f(c):
    page(c, FULL, 2.35)
    s = 0.405
    for k in range(7):
        y, x, w = 5.35 - 0.8 * k, 0.95, row(k)
        if k > 1:
            assert w == row(k - 1) + row(k - 2)
        c.text((0.3, y), str(k + 1), size="small", color="mutedtext")
        for q in w:
            d = s * (GOLD if q == "L" else 1)
            c.rounded_rect(x + 0.02, y - 0.24, x + d - 0.02, y + 0.24, 0.05, color="ink", fill=TILE_A if q == "L" else TILE_B, width=0.6)
            c.text((x + d / 2, y), q, size="small")
            x += d
        c.text((x + 0.12, y), f"{len(w)}", size="small", color="mutedtext", pos="right")
