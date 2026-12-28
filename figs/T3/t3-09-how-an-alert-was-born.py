"""T3, Chapter 9, fig:dlt-how-an-alert-was-born. An invented story in three steps: many tested molecules, the few that acted share
one general shape, and so the shape becomes a card that says "ask". No real group, no real harm."""

from _t3 import GREY, arrow, page, says, words
from _t3_09 import ASK, bead
from chb.figlib import figure


@figure("t3-09-how-an-alert-was-born", size=(5.3, 2.6), kind="story",
        alt="Three steps, left to right. First, a cloud of many dots, a few of them dark. Second, the dark ones gathered, and each "
            "carries the same little ring. Third, a card showing that ring with the word ask. The story is invented, as the note "
            "says.")
def born(c):
    page(c, 5.3, 2.6)
    y = 3.9
    # step 1: a crowd tested, a few acted (dark)
    dark = {3, 11, 18}
    for k in range(24):
        gx = 0.8 + (k % 6) * 0.3
        gy = y + 0.6 - (k // 6) * 0.3
        bead(c, gx, gy, r=0.1, colour="ink" if k in dark else GREY, ring=k not in dark)
    words(c, 1.55, y - 1.5, ["many drawn and", "tested"], colour="ink", size="small")

    arrow(c, [(3.0, y), (4.2, y)], kind="mass", colour=GREY)

    # step 2: the few that acted, each with the same ring
    for i in range(3):
        bx = 5.3 + i * 0.0
        by = y + 0.7 - i * 0.7
        bead(c, bx, by, r=0.12, colour="ink")
        c.circle((bx + 0.45, by), 0.17, fill=None, color=ASK, width=1.3)
        c.segment((bx + 0.12, by), (bx + 0.28, by), color="ink", width=0.9)
    words(c, 5.5, y - 1.5, ["the few that acted", "share one shape"], colour="ink", size="small")

    arrow(c, [(6.7, y), (7.9, y)], kind="mass", colour=GREY)

    # step 3: the shape becomes a card that asks
    c.rounded_rect(8.8, y - 0.9, 10.6, y + 1.0, 0.12, color=GREY, width=1.0, fill="#FFFFFF")
    c.circle((9.7, y + 0.2), 0.3, fill=None, color="ink", width=1.4)
    words(c, 9.7, y - 0.55, "ask", colour=ASK)
    words(c, 11.9, y, ["so the shape", "becomes a", "question on", "a card"], colour="ink", size="small")

    says(c, 13.2, 0.5, "invented to show how an alert comes to be")
