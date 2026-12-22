"""F2, Chapter 12, fig:nbk-erased. The same repair made in two ways, seen a year later."""

from _f2_12 import ASK, OK, hand, page, said, smudge, strike, title

from chb.figlib import FULL, figure

HIGH = 3.5


@figure("f2-12-erased-and-struck", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Two pages. On the left the old number was rubbed out: a grey stain with 12.6 g on it, and below the question what stood here, and why. On the right 16.2 g has a "
            "line through it, 12.6 g stands beside it with the reason, and below it says: swapped digits, checked, closed.")
def erased_and_struck(c):
    c.view(0, 13.46, 0, HIGH)
    for x0, name, colour in ((0.1, "rubbed out", ASK), (6.9, "struck out", OK)):
        line = page(c, x0, 0.95, x0 + 6.4, HIGH - 0.05, step=0.55, first=0.45)
        title(c, x0 + 3.2, line(0), name, color=colour)
        hand(c, x0 + 0.3, line(1), "dish + salt", size="small")
        if name == "rubbed out":
            smudge(c, x0 + 2.35, x0 + 3.75, line(1), 0.36)
            hand(c, x0 + 2.5, line(1), "12.6 g", size="small")
            said(c, x0 + 3.2, 0.45, "What stood here, and why did it go?", pos="center", color=colour)
        else:
            hand(c, x0 + 2.4, line(1), "16.2 g", size="small")
            strike(c, x0 + 2.32, x0 + 3.55, line(1), width=1.1)
            hand(c, x0 + 3.85, line(1), "12.6 g", size="small")
            hand(c, x0 + 0.3, line(2), "digits swapped, read again. 17 April, L.")
            said(c, x0 + 3.2, 0.45, "A slip of the eye, found on the same day.", pos="center", color=colour)
