"""M3, Chapter 1, Section 3. A model of the inside of two bars: many small grains or few coarse ones."""

# names
import math

from _m3 import LINE, page, rect, says, words
from _micro import starts

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure
# end

H = 3.1
S, SHARE, LINES = 4.9, 0.09, 13


def grains_of(n, seed):
    """n equal round grains that fill the share SHARE of a square, and their radius."""
    r = S * math.sqrt(SHARE / n / math.pi)
    return [(r + (S - 2 * r) * x / S, r + (S - 2 * r) * y / S) for x, y in starts(n, S, S, seed=seed, near=0.8)], r


def met(places, r, y):
    """Where a row that glides from left to right at the height y meets grains: the left ends."""
    return sorted(x - math.sqrt(r * r - (v - y) ** 2) for x, v in places if abs(v - y) < r)


@figure("m3-01-look-inside-both", size=(FULL, H), kind="particles",
        alt="Two squares with the same dark area. On the left it is spread over 150 small round grains, on the right over 12 large ones. Rows that glide from left to right stop at red marks, and there are far more marks on the left.")
def draw(c):
    page(c, FULL, H)
    for x0, n, seed, name in ((1.0, 150, 5, "small and close: hard"), (7.6, 12, 9, "coarse and far apart: soft")):
        places, r = grains_of(n, seed)
        y0, stops = 1.75, 0
        rect(c, x0, y0, x0 + S, y0 + S, colour=LINE, width=1.2, fill="#E5E7EB", layer=BACK)
        for x, y in places:
            c.circle((x0 + x, y0 + y), r, n=40, fill="#374151", color="#111827", width=0.4, layer=MAIN)
        for k in range(LINES):
            y = S * (k + 0.5) / LINES
            c.segment((x0, y0 + y), (x0 + S, y0 + y), color="#6B7280", width=0.5, layer=FILL)
            for x in met(places, r, y):
                stops += 1
                c.segment((x0 + x, y0 + y - 0.11), (x0 + x, y0 + y + 0.11), color="#B91C1C", width=1.7, layer=MARK)
        words(c, x0 + S / 2, y0 + S + 0.3, rf"\textbf{{{name}}}")
        words(c, x0 + S / 2, y0 - 0.32, f"{n} grains, {stops} stops on {LINES} rows")
    words(c, 0.3, 0.75, "The dark area is 9 percent in both. A red mark is a place where a gliding row gets stuck.", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.25, "model, counted by a program")
