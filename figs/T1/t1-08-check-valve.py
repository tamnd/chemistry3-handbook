"""T1, Chapter 8, Section 4. Five sentences about a stream that has gone through a valve. The answers are in the solutions."""

from _t1 import MASS, arrow, page, words
from _t1_08 import GREY, panel, valve

from chb.figlib import FULL, figure

H = 2.3
SENTENCES = ("the enthalpy is as before", "the pressure is lower", "it is colder", "a part of it has turned into steam", "it has given heat to the valve")


@figure("t1-08-check-valve", size=(FULL, H), kind="drawing",
        alt="A stream goes through a valve. Beside it a card with five sentences and three empty boxes for each: the enthalpy is as before; the pressure is lower; it is colder; a part of it has turned into steam; it has given heat to the valve. The three boxes are for: each stream, some, none.")
def way(c):
    page(c, FULL, H)
    arrow(c, [(0.3, 2.7), (3.6, 2.7)], "mass", MASS, width=1.6)
    valve(c, 1.85, 2.7, 0.42)
    words(c, 1.85, 1.75, "a stream")
    panel(c, 4.2, 0.2, 13.3, 5.6)
    words(c, 4.45, 5.1, "After the valve", pos="right")
    xs = (10.55, 11.65, 12.65)
    for x, t in zip(xs, ("each", "some", "none")):
        words(c, x, 5.1, t, colour=GREY)
    for k, t in enumerate(SENTENCES):
        y = 4.25 - 0.85 * k
        words(c, 4.45, y, t, pos="right")
        c.segment((4.45, y + 0.42), (13.05, y + 0.42), color="muted", width=0.4)
        for x in xs:
            c.path([(x - 0.16, y - 0.16), (x + 0.16, y - 0.16), (x + 0.16, y + 0.16), (x - 0.16, y + 0.16)], closed=True, width=0.9, fill="white")
