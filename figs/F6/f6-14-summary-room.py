"""F6, Chapter 14, fig:wim-summary. The empty chair of the first chapter, now with an empty card, in a room with an open door."""

from _f6_14 import CREAM, FULL, GREY, SOFT, WOOD, chair, door, figure, page, rect, say


@figure("f6-14-summary-room", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A room with an open door on the left and an empty chair in the middle. A large blank card leans on the chair, with three empty lines for a name, a date and a source.")
def room(c):
    page(c, FULL, 2.2)
    c.segment((0.4, 0.75), (13.0, 0.75), color=SOFT, width=2.0)
    door(c, 2.4, 0.78, 2.2, 4.1, ajar=0.8)
    chair(c, 6.3, 0.45, 2.1)
    rect(c, 7.9, 0.5, 12.3, 3.3, WOOD, CREAM, 1.4)
    for k, w in enumerate(("name", "what this person did", "where it stands")):
        y = 2.6 - 0.8 * k
        c.segment((8.3, y), (11.9, y), color=GREY, width=1.0)
        say(c, 8.3, y - 0.24, w, pos="right", color=GREY)
