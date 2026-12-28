"""M3, Chapter 9, opening. One bag with a spot of fat, in front of the daylight and on a dark table."""

from _m3_09 import BACK, bag, page, words

from chb.figlib import FULL, figure

H = 2.75
COLOURS = "real"


@figure("m3-09-opening-spot-in-a-bag", size=(FULL, H), kind="drawing",
        alt="The same paper bag twice. Left it is held in front of a window by day: the paper looks dull and brown, and the spot of fat is bright like a small pane. Right it lies "
            "on a dark table: the paper looks bright, and the spot is the darkest place of it.")
def opening(c):
    page(c, FULL, H)
    # left: the window by day
    c.polygon([(0.4, 0.95), (6.3, 0.95), (6.3, 6.35), (0.4, 6.35)], color="#8A6B45", width=2.4, fill="#CBE6F6", layer=BACK)
    c.polygon([(0.45, 1.0), (6.25, 1.0), (6.25, 2.15), (0.45, 1.9)], color=None, fill="#A9CF9A", layer=BACK)
    c.circle((5.55, 5.6), 0.38, color="#F5C542", width=0.8, fill="#FFF1B8", layer=BACK)
    c.segment((3.35, 0.95), (3.35, 6.35), color="#8A6B45", width=2.0, layer=BACK)
    bag(c, 1.7, 1.6, 3.3, 4.1, "#B08D5F", "#6B4F2C", spot="#FFF3CF", rim="#D9BE8C")
    # right: the dark table
    c.polygon([(7.1, 0.95), (13.0, 0.95), (13.0, 6.35), (7.1, 6.35)], color="#1C1917", width=1.0, fill="#3B2F2A", layer=BACK)
    for y in (1.9, 3.15, 4.4, 5.5):
        c.segment((7.15, y), (12.95, y + 0.12), color="#2A211D", width=0.8, layer=BACK)
    bag(c, 8.4, 1.6, 3.3, 4.1, "#EBDCBB", "#A48A5C", spot="#8B7349", rim="#A48A5C")
    words(c, 3.35, 0.45, "in front of the window by day")
    words(c, 10.05, 0.45, "on a dark table")
