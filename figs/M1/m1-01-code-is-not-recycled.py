"""M1, Chapter 1, fig:btl-code-is-not-recycled. The share of plastic waste that was recycled in the United States in 2018."""

from _m1_01 import GREY, RIGHT, lines, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

W = FULL * 0.95
SHARE = 8.7                                               # per cent of 35.7 million US tons, as the EPA counts it for 2018


@figure("m1-01-code-is-not-recycled", size=(W, 1.75), kind="graph",
        alt="A hundred small squares in five rows of twenty. Eight squares and most of a ninth are green: recycled. The others are grey.")
def share(c):
    page(c, W, 1.75)
    s = 0.36
    for k in range(100):
        x, y = 0.5 + 0.41 * (k % 20), 3.55 - 0.41 * (k // 20)
        part = max(0.0, min(1.0, SHARE - k))
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint(GREY, 0.75), color=GREY, width=0.5, layer=FILL)
        if part:
            c.polygon([(x, y), (x + s * part, y), (x + s * part, y + s), (x, y + s)], fill=RIGHT, color=RIGHT, width=0.5)
    words(c, 9.0, 3.73, "recycled", RIGHT, pos="right")
    lines(c, 9.0, 2.5, ["burnt or put", "into a landfill"], GREY, pos="right")
    words(c, 4.6, 1.2, "one square is one piece of a hundred")
    words(c, 4.6, 0.6, "United States, 2018")
