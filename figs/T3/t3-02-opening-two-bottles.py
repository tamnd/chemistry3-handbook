"""T3, Chapter 2, fig:hzx-opening-two-bottles. Two bottles on a shelf, a worker, a clock with one shift."""

from _t3 import GREY, page, words
from _t3_02 import bottle, clock, lines_of_text, person, room, skull, table
from chb.figlib import FULL, figure


@figure("t3-02-opening-two-bottles", size=(FULL, 2.9), kind="drawing",
        alt="A small room without a window. On a shelf stand two closed bottles. The label of the left one has a red square on its "
            "corner with a skull. The label of the right one has only grey lines. A person stands between a table and the shelf. A "
            "clock on the wall shows the hours from eight to four in grey.")
def views(c):
    page(c, FULL, 2.9)
    room(c, 0.4, 0.4, 13.0, 7.0)
    c.segment((1.0, 3.2), (6.6, 3.2), color="ink", width=2.2)
    for x in (1.5, 6.1):
        c.path([(x, 3.2), (x, 2.7), (x + (0.4 if x < 3 else -0.4), 3.2)], color="ink", width=1.1)
    m = bottle(c, 2.5, 3.24, 1.7, 3.0)
    skull(c, m[0], m[1], 0.62)
    m = bottle(c, 5.1, 3.24, 1.7, 3.0)
    lines_of_text(c, m[0], m[1], 1.0, 5, 0.22)
    words(c, 2.5, 1.9, "this one?")
    words(c, 5.1, 1.9, "or this one?")
    person(c, 8.3, 0.45, 3.3)
    table(c, 9.3, 12.3, 1.75, 1.33)
    clock(c, 10.8, 5.0, 1.05)
    words(c, 10.8, 3.45, "8 to 16 o'clock")
    words(c, 10.8, 2.25, "small room, no window", colour=GREY)
