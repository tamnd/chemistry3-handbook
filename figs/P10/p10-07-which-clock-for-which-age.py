"""P10, Chapter 7, section 6. The reach of five ways to date, on powers of ten."""

import math

from _p10_07 import ARGON, CARBON, GREY, LEAD, WOOD, page, plot, rect, says, words

from chb.figlib import FULL, figure, tint

H = 2.7
ROWS = (("written years", 1, 5e3, GREY), ("tree rings", 1, 1.4e4, WOOD), ("radiocarbon", 300, 5e4, CARBON), ("potassium-argon", 5e3, 4.5e9, ARGON), ("uranium-lead", 1e6, 4.5e9, LEAD))


@figure("p10-07-which-clock-for-which-age", size=(FULL, H), kind="graph",
        alt="Five bars on an axis of powers of ten years. Written years reach back about 5 thousand and tree rings about 14 thousand. Radiocarbon goes from a few hundred to 50 thousand, potassium-argon from several thousand to 4.5 thousand million, and uranium-lead from about a million to 4.5 thousand million.")
def draw(c):
    page(c, FULL, H)
    names = {0: "1", 3: "1 thousand", 6: "1 million", 9: "1,000 million"}
    at = plot(c, (3.3, 1.3, 12.9, 6.4), (0, 10), (0, 5), (0, 3, 6, 9), (), "years back", "", grid=True, tick=names.get)
    for k, (what, a, b, colour) in enumerate(ROWS):
        (x0, y0), (x1, y1) = at(math.log10(a), 4.22 - k), at(math.log10(b), 4.78 - k)
        rect(c, x0, y0, x1, y1, colour=colour, fill=tint(colour, 0.5), dash="dashed" if k < 2 else "solid")
        words(c, 3.1, (y0 + y1) / 2, what, pos="left")
    words(c, *at(5.8, 4.0), "no decay needed", colour="mutedtext", pos="right")
    says(c, 13.35, 0.2, "drawn, rounded limits")
