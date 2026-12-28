"""M3, Chapter 2, Section 2.6. A line over a net of borders."""

# names
from _m3 import CRACK, page, says, words
from _micro import cells, cuts, grains, starts

from chb.figlib import FULL, LABEL, MARK, figure
# end

H = 2.1


@figure("m3-02-line-that-cuts", size=(FULL, H), kind="drawing",
        alt="A net of grey patches with a straight red line of 400 micrometres across it. Sixteen dots with numbers mark the places where the line cuts a border.")
def draw(c):
    page(c, FULL, H)
    W, T = 12.6, 3.4
    seeds = starts(56, W, T, 27)
    grains(c, cells(seeds, W, T), 0.43, 1.0, width=1.0)
    c.segment((0.73, 2.9), (12.73, 2.9), color=CRACK, width=1.8, layer=MARK)
    found = cuts(seeds, 1.9, 0.3, 12.3)
    if len(found) != 16:
        raise ValueError(f"{len(found)} cuts")
    for x in (0.73, 12.73):
        c.segment((x, 2.75), (x, 3.05), color=CRACK, width=1.8, layer=MARK)
    for k, x in enumerate(found):
        c.circle((0.43 + x, 2.9), 0.075, fill=CRACK, color="#FFFFFF", width=0.6, layer=LABEL)
        words(c, 0.43 + x, 3.2, str(k + 1), colour=CRACK)
    words(c, 0.43, 4.75, "the line is 400 µm long and cuts 16 borders: 400 µm / 16 = 25 µm", pos="right")
    says(c, 13.35, 0.4, "drawn, the pattern by a program")
