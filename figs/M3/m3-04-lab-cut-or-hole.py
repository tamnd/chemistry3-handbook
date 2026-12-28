"""M3, Chapter 4, home lab. The two shapes of the paper strips, with their measures."""

# names
from _m3 import CRACK, GREY, RIGHT, page, rect, says, words

from chb.figlib import FULL, MAIN, MARK, figure, tint
# end

H = 3.2
X0, S = 1.7, 0.5                                         # the left end, and centimetres on the page for one of the strip


@figure("m3-04-lab-cut-or-hole", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two strips of paper, 20 centimetres long and 15 millimetres wide. The upper one has a round hole in the middle of its width, 6 centimetres from the left end, and a straight cut across, as wide as the hole, 6 centimetres from the right end. The lower one is 5 centimetres wide. At the left it has a slit across with a round hole at each of its two ends, and at the right a straight cut of the same total width.")
def strips(c):
    page(c, FULL, H)
    long, wide, hole = 20 * S, 1.5 * S * 1.6, 0.6 * S * 1.6

    def strip(y):
        rect(c, X0, y - wide / 2, X0 + long, y + wide / 2, colour=GREY, width=1.1, fill="#ffffff")
        for a, b in ((X0, X0 + 0.9), (X0 + long - 0.9, X0 + long)):
            rect(c, a, y - wide / 2, b, y + wide / 2, colour=GREY, width=0.6, fill=tint(GREY, 0.8), layer=MAIN)

    y = 6.55
    strip(y)
    c.circle((X0 + 6 * S, y), hole / 2, fill=tint(RIGHT, 0.8), color=RIGHT, width=1.4, layer=MARK)
    c.segment((X0 + 14 * S, y - hole / 2), (X0 + 14 * S, y + hole / 2), color=CRACK, width=2.4)
    for a, b, colour in ((0, 6, RIGHT), (14, 20, CRACK)):
        c.path([(X0 + a * S, y + 0.95), (X0 + b * S, y + 0.95)], arrow="<->", color=colour, width=1.0)
        words(c, X0 + (a + b) / 2 * S, y + 1.25, "6 cm", colour=colour)
    words(c, X0 + 6 * S, y - 1.0, "a round hole", colour=RIGHT)
    words(c, X0 + 14 * S, y - 1.0, "a straight cut", colour=CRACK)
    c.path([(X0, y), (X0 + long, y)], color=GREY, width=0.5, dash="dotted")
    words(c, X0 + 10 * S, y - 1.0, "as wide as")
    words(c, X0 + 10 * S, y + 0.95, "20 cm by 15 mm", colour="mutedtext")
    words(c, X0 / 2 + 0.05, y, ["ten", "of these"], line=0.4)
    y, broad, r, half = 2.95, 5 * S, 0.3 * S, 1.6 * S
    rect(c, X0, y - broad / 2, X0 + long, y + broad / 2, colour=GREY, width=1.1, fill="#ffffff")
    for a, b in ((X0, X0 + 0.9), (X0 + long - 0.9, X0 + long)):
        rect(c, a, y - broad / 2, b, y + broad / 2, colour=GREY, width=0.6, fill=tint(GREY, 0.8), layer=MAIN)
    c.path([(X0, y), (X0 + long, y)], color=GREY, width=0.5, dash="dotted")
    m = X0 + 6 * S
    c.segment((m, y - half + r), (m, y + half - r), color=CRACK, width=2.0)
    for s in (-1, 1):
        c.circle((m, y + (half - r) * s), r, fill=tint(RIGHT, 0.8), color=RIGHT, width=1.3, layer=MARK)
    c.segment((X0 + 14 * S, y - half), (X0 + 14 * S, y + half), color=CRACK, width=2.4)
    words(c, X0 + 10 * S, y + broad / 2 + 0.3, "20 cm by 5 cm", colour="mutedtext")
    words(c, X0 + 10 * S, y - 0.3, "the fold", colour="mutedtext")
    words(c, m - 0.95, y + 0.5, ["round", "ends"], colour=RIGHT)
    words(c, X0 + 14 * S + 0.95, y + 0.5, ["straight", "cut"], colour=CRACK)
    words(c, X0 / 2 + 0.05, y, ["two", "of these"], line=0.4)
    words(c, X0, 1.3, "hold here", pos="right", colour="mutedtext")
    words(c, X0 + long, 1.3, "and here", pos="left", colour="mutedtext")
    says(c, 13.35, 0.25, "drawn; the narrow strip is drawn a little too wide")
