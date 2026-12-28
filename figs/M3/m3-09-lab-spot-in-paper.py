"""M3, Chapter 9, fig:lum-lab-spot. The sheet of the lab: two spots, W and O, against a window and on a dark table."""

from _m3_09 import BACK, FILL, MARK, blob, page, rect, words

from chb.figlib import FULL, figure

H = 2.7
COLOURS = "real"


def sheet(c, x, y, w, h, paper, spot, pencil):
    rect(c, x, y, x + w, y + h, colour="#9A8F78", width=1.0, fill=paper, layer=FILL)
    for u, name, seed in ((0.27, "W", 5), (0.73, "O", 9)):
        cx, cy = x + u * w, y + 0.6 * h
        c.polygon(blob(cx, cy, 0.56, 0.54, seed, rough=0.04), color=None, fill=spot, layer=FILL)
        c.circle((cx, cy), 0.66, color=pencil, width=0.9, layer=MARK)
        words(c, cx, y + 0.17 * h, name)


@figure("m3-09-lab-spot-in-paper", size=(FULL, H), kind="drawing",
        alt="One sheet of paper twice. Left it is held in front of a window: the two round spots, marked W and O, are brighter than the dry paper around them. Right it lies on a dark table: the same two spots are darker than "
            "the paper.")
def lab(c):
    page(c, FULL, H)
    rect(c, 0.5, 0.95, 6.1, 5.9, colour="#8A6B45", width=3.0, fill="#DFF0FA", layer=BACK)
    c.segment((3.3, 0.95), (3.3, 5.9), color="#8A6B45", width=2.4, layer=BACK)
    sheet(c, 1.15, 1.9, 4.3, 3.0, "#D9CDB2", "#FFFBEA", "#57534E")
    rect(c, 7.3, 0.95, 12.95, 5.9, colour="#1F2937", width=1.2, fill="#3F4754", layer=BACK)
    sheet(c, 7.97, 1.9, 4.3, 3.0, "#FFFDF6", "#B8AC93", "#57534E")
    words(c, 3.3, 6.35, "in front of a window")
    words(c, 10.12, 6.35, "on a dark table")
    words(c, 6.73, 0.4, "W: water, O: oil, the paper between them is dry", colour="mutedtext")
