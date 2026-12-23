"""P4, Chapter 6, fig:nev-check-stock. A shop door with a counter and a ticket with the time of the visit."""

from _p4_06 import FORWARD, WIDE, card, page, tint

from chb.figlib import figure

assert 120 / 60 * 5 == 10


@figure("p4-06-check-stock", size=(WIDE, 1.75), kind="drawing",
        alt="A shop from the outside with a door and a window. Over the door a counter shows 120 in this hour. Beside it hangs a paper ticket that "
            "says: came 14:05, left 14:10. In the window stands a question mark: how many are inside?")
def shop(c):
    page(c, WIDE, 1.75)
    c.segment((0.2, 0.45), (10.6, 0.45), width=1.1)
    c.path([(0.6, 0.45), (6.9, 0.45), (6.9, 3.75), (0.6, 3.75)], closed=True, width=1.0, fill=tint(FORWARD, 0.93))
    c.path([(1.0, 0.45), (2.5, 0.45), (2.5, 2.6), (1.0, 2.6)], closed=True, width=1.0, fill="white")
    c.point((2.3, 1.5), r=1.8)
    card(c, 0.85, 2.85, 2.65, 3.5, color="ink")
    c.text((1.75, 3.18), "120", pos="center", tick=True)
    c.text((2.85, 3.18), "came in this hour", pos="right", gap=0)
    c.path([(3.0, 1.0), (6.4, 1.0), (6.4, 2.6), (3.0, 2.6)], closed=True, width=1.0, fill="white")
    c.text((4.7, 1.8), "how many inside?", pos="center", color=FORWARD)
    card(c, 7.5, 1.1, 10.4, 3.1, color="muted")
    c.text((8.95, 2.65), "a mean visit", pos="center", color="muted")
    c.text((8.95, 2.1), "came 14:05", pos="center")
    c.text((8.95, 1.6), "left 14:10", pos="center")
