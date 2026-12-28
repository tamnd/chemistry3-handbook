"""M3, Chapter 4, home lab. The empty sheet: where did each strip tear first?"""

# names
from _m3 import CRACK, GREY, RIGHT, page, rect, says, words

from chb.figlib import FULL, figure, tint
# end

H = 3.1


@figure("m3-04-lab-first-place", size=(FULL, H), aspect="auto", kind="drawing",
        alt="An empty sheet for the home lab. Above, two boxes for the width of the hole and the width of the strip. Below, a table with ten columns for the strips 1 to 10 and three rows: at the hole, at the cut, somewhere else. At the right a column for the sums. Under it one line for the two strips with the slit.")
def sheet(c):
    page(c, FULL, H)
    words(c, 0.5, 7.2, "width of the hole", pos="right")
    rect(c, 3.7, 6.9, 5.2, 7.5, width=0.9)
    words(c, 5.25, 7.2, "mm", pos="right")
    words(c, 7.1, 7.2, "width of the strip", pos="right")
    rect(c, 10.3, 6.9, 11.8, 7.5, width=0.9)
    words(c, 11.85, 7.2, "mm", pos="right")
    x0, w, y1, h = 3.3, 0.86, 5.6, 0.95
    words(c, 0.5, 6.0, "it tore", pos="right", colour="mutedtext")
    for k in range(10):
        words(c, x0 + (k + 0.5) * w, 6.0, str(k + 1), colour="mutedtext")
    words(c, x0 + 10.65 * w, 6.0, "sum", colour="mutedtext")
    for r, (t, colour) in enumerate((("at the hole", RIGHT), ("at the cut", CRACK), ("somewhere else", GREY))):
        y = y1 - r * h
        words(c, 0.5, y - h / 2, t, pos="right", colour=colour)
        for k in range(10):
            rect(c, x0 + k * w, y - h, x0 + (k + 1) * w, y, colour=GREY, width=0.7)
        rect(c, x0 + 10.15 * w, y - h, x0 + 11.15 * w, y, width=1.2, fill=tint(GREY, 0.93))
    words(c, 0.5, 1.75, "the two strips with the slit tore", pos="right")
    c.segment((6.9, 1.5), (12.8, 1.5), color=GREY, width=0.8)
    says(c, 13.35, 0.3, "not filled in: this is your sheet")
