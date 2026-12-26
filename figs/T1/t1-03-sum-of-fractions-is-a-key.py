"""T1, Chapter 3, Section 4. The shares of a stream add up to one, so the last one follows."""

from _t1 import GREY, SUGAR, WATER, page, tint, words
from _t1_03 import FILL

from chb.figlib import FULL, figure

H = 2.1
OIL = "#B7791F"
ROWS = (("syrup", (("sugar 65", 65, SUGAR),), "100 - 65 = 35", 35, "one share given"), ("a sauce", (("oil 30", 30, OIL), ("salt 5", 5, GREY)), "100 - 30 - 5 = 65", 65, "two shares given"))
for _, parts, _, last, _ in ROWS:
    assert sum(p[1] for p in parts) + last == 100


@figure("t1-03-sum-of-fractions-is-a-key", size=(FULL, H), kind="drawing",
        alt="Two bars of the same length, each for 100 percent of a stream. Syrup: sugar 65 is given, and the rest is water, 35, with a dashed edge. A sauce: oil 30 and salt 5 are given, and the rest is water, 65, with a dashed edge. The last share follows each time.")
def way(c):
    page(c, FULL, H)
    x0, k = 1.9, 0.076
    for y, (name, parts, sum_, last, note) in zip((3.3, 1.2), ROWS):
        words(c, x0 - 0.15, y + 0.45, name, pos="left")
        x = x0
        for text, v, colour in parts:
            c.path([(x, y), (x + k * v, y), (x + k * v, y + 0.9), (x, y + 0.9)], closed=True, width=1.0, fill=tint(colour, 0.55), layer=FILL)
            if v > 10:
                words(c, x + k * v / 2, y + 0.45, text)
            else:
                words(c, x + k * v / 2, y + 1.15, text)
            x += k * v
        c.path([(x, y), (x + k * last, y), (x + k * last, y + 0.9), (x, y + 0.9)], closed=True, width=1.0, dash="dashed", color=WATER, fill=tint(WATER, 0.88), layer=FILL)
        words(c, x + k * last / 2, y + 0.45, f"water {last}")
        words(c, x0 + 7.8, y + 0.65, note, pos="right")
        words(c, x0 + 7.8, y + 0.2, "the last one follows", pos="right", colour="mutedtext")
    words(c, x0 + 3.8, 0.5, "each bar: 100 percent of one stream", colour="mutedtext")
