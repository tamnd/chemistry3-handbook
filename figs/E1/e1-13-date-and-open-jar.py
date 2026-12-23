"""E1, Chapter 13, fig:cla-date-and-open-jar. The hourglass with a date, and the open jar with a number of months."""

from _e1 import page
from _e1_13 import BACK_SIDE, FRONT, GREY, note

from chb.figlib import FILL, FULL, figure, tint


@figure("e1-13-date-and-open-jar", size=(FULL, 2.3), kind="drawing",
        alt="On the left an hourglass with the date 05 2027. A line of time under it runs from made to the date, and the date does not depend on the opening. On the "
            "right an open jar with 12 M. Its line of time begins on the day when the jar is opened and is twelve months long.")
def signs(c):
    page(c, FULL, 2.3)
    x, y = 1.7, 4.0
    for s in (1, -1):
        c.path([(x - 0.75, y + 1.25 * s), (x + 0.75, y + 1.25 * s), (x + 0.07, y), (x - 0.07, y)], closed=True, color="ink", width=1.3, fill=tint(FRONT, 0.6 if s < 0 else 0.92),
               layer=FILL)
        c.segment((x - 0.9, y + 1.25 * s), (x + 0.9, y + 1.25 * s), color="ink", width=2.4)
    note(c, 3.0, 4.25, ["05/2027", "a date"])
    x = 8.7
    c.rounded_rect(x - 0.9, 2.75, x + 0.9, 4.3, 0.15, color="ink", width=1.3, fill=tint(BACK_SIDE, 0.75), layer=FILL)
    c.path([(x - 0.95, 4.3), (x + 0.95, 4.3)], color="ink", width=2.0)
    c.path([(x - 0.85, 4.65), (x - 0.72, 5.2), (x + 0.98, 4.95), (x + 0.85, 4.4)], closed=True, color="ink", width=1.3, fill=tint(BACK_SIDE, 0.75), layer=FILL)
    note(c, x, 3.5, "12 M", "center")
    note(c, 10.1, 4.25, ["12 months", "after opening"])
    for x0, x1, a, b, colour in ((0.6, 5.9, "made", "the date", FRONT), (7.4, 12.7, "made", "", BACK_SIDE)):
        c.arrow((x0, 1.35), (x1, 1.35), color=GREY, width=1.0)
        c.segment((x0, 1.2), (x0, 1.5), width=1.0)
        note(c, x0, 0.85, a, "center" if x0 > 1 else "right")
    c.segment((0.6, 1.35), (4.7, 1.35), color=FRONT, width=3.0)
    c.segment((4.7, 1.15), (4.7, 1.55), color=FRONT, width=1.3)
    note(c, 4.7, 0.85, "05/2027", "center", FRONT)
    note(c, 2.65, 1.75, "keeps until", "center", "mutedtext")
    c.segment((9.3, 1.35), (11.9, 1.35), color=BACK_SIDE, width=3.0)
    for q, t in ((9.3, "opened"), (11.9, "end")):
        c.segment((q, 1.15), (q, 1.55), color=BACK_SIDE, width=1.3)
        note(c, q, 0.85, t, "center", BACK_SIDE)
    note(c, 10.6, 1.75, "12 months", "center", "mutedtext")
