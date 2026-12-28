"""B3, Chapter 9, fig:rbs-without-paying. The same two rooms without a payment: the second one has a back door, and the gain is lost."""

from _b3 import EDGE, page, tint
from _b3_01 import lines, words
from _b3_09 import WRONGS, room
from chb.figlib import FULL, figure


@figure("b3-09-without-paying", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Two plans of two rooms in a row with a door from each room to the outside. With a payment the outer door of the second room only lets out, and the share of wrong partners is 1 in 10,000. Without a payment that door goes both ways, wrong partners come in through it, and the share is 1 in 100.")
def without(c):
    page(c, FULL, 2.9)
    for x, title, paid, share in ((0.1, "with a payment", True, "1 in 10,000"), (6.9, "without a payment", False, "1 in 100")):
        words(c, x + 3.2, 7.05, title)
        room(c, x + 0.2, 3.1, 2.3, 2.7, "room 1")
        room(c, x + 3.9, 3.1, 2.3, 2.7, "room 2")
        words(c, x + 1.35, 4.2, "1 in 100")
        words(c, x + 5.05, 4.2, share, colour="ink" if paid else WRONGS)
        c.arrow((x + 2.6, 4.45), (x + 3.8, 4.45), color=EDGE, width=1.8, **({} if paid else {"both": True}))
        if paid:
            c.rounded_rect(x + 2.72, 4.75, x + 3.62, 5.3, 0.08, fill="#FEF3C7", color="#B45309", width=1.1)
            words(c, x + 3.17, 5.02, "GTP", colour="#B45309")
        c.arrow((x + 1.35, 3.0), (x + 1.35, 1.75), color=EDGE, width=1.8, both=True)
        c.arrow((x + 5.05, 3.0), (x + 5.05, 1.75), color=EDGE if paid else WRONGS, width=1.8, **({} if paid else {"both": True}))
        lines(c, x + 3.2, 1.25, ["outside: as many wrong ones", "as right ones"])
    c.segment((6.73, 0.5), (6.73, 6.9), color=tint(EDGE, 0.6), width=0.8)
