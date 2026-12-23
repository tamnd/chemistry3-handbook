"""E1, Chapter 13, fig:cla-strong-sign-small-risk. A strong cleaner in a good cage, and a mild one in none."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, PLUM, WARN, note
from _e1_13b import bottle, lock, person
from _e1_signs import pictogram

from chb.figlib import FILL, FULL, figure, tint

COLOURS = "real"


@figure("e1-13-strong-sign-small-risk", size=(FULL, 2.7), kind="drawing",
        alt="Two pictures. On the left a closed bottle with the sign for things that destroy skin stands in a high cupboard with a lock, and a child stands far "
            "under it. On the right a bottle with the exclamation mark stands without a lid on the edge of a bath, and a child reaches for it.")
def places(c):
    page(c, FULL, 2.7)
    floor = 1.65
    for x in (0.4, 7.1):
        c.segment((x, floor), (x + 5.95, floor), color=GREY, width=1.0)
    c.path([(0.6, 3.75), (3.5, 3.75), (3.5, 6.4), (0.6, 6.4)], closed=True, color="#8A6D00", width=1.6, fill=tint("#8A6D00", 0.9), layer=FILL)
    bottle(c, 1.1, 3.8, 1.35, 1.9, PLUM, example=False)
    pictogram(c, 1.775, 4.7, 0.6, "GHS05")
    lock(c, 3.5, 5.0, 0.6)
    person(c, 5.1, floor, 2.4)
    c.rounded_rect(7.4, floor, 10.7, floor + 1.35, 0.3, color="#1D4ED8", width=1.3, fill=tint("#1D4ED8", 0.88), layer=FILL)
    note(c, 8.6, floor + 0.65, "bath", "center", "mutedtext")
    bottle(c, 9.35, floor + 1.38, 1.15, 1.7, BACK_SIDE, lid=False, example=False)
    pictogram(c, 9.925, floor + 2.2, 0.5, "GHS07")
    person(c, 11.4, floor, 2.4, reach=-1)
    note(c, 2.05, 3.3, "too high for a child", "center", "mutedtext")
    note(c, 9.1, 4.5, ["no lid,", "in reach"], "left", "mutedtext")
    for x, can, will in ((0.5, "more", "small, while it is locked"), (7.2, "less", "large, today")):
        note(c, x, 1.1, "it can do: " + can, colour=WARN)
        note(c, x, 0.55, "risk: " + will, colour=FRONT)
