"""F2, Chapter 12, fig:nbk-strike. A wrong number and its repair, in four frames."""

from _f2_12 import ASK, OK, hand, number, page, said, strike

from chb.figlib import FULL, figure

HIGH = 5.0
SAY = ["It says 12.6. You write 16.2.", "One line. It can still be read.", "The new value beside it.", "Why, when and who."]


@figure("f2-12-strike-do-not-erase", size=(FULL, HIGH / 2.54), kind="drawing",
        alt="Four frames of one line on a page. 1: dish and salt 16.2 g. 2: 16.2 g has one line through it and can still be read. 3: 12.6 g stands beside it. 4: below stands "
            "digits swapped, read again, 17 April, L.")
def strike_do_not_erase(c):
    c.view(0, 13.46, 0, HIGH)
    for k in range(4):
        x0, y0 = 0.1 + 6.75 * (k % 2), 2.62 - 2.5 * (k // 2)
        line = page(c, x0, y0 + 0.55, x0 + 6.4, y0 + 2.25, step=0.55, first=0.5)
        hand(c, x0 + 0.3, line(0), "dish + salt", size="small")
        hand(c, x0 + 2.4, line(0), "16.2 g", size="small")
        if k > 0:
            strike(c, x0 + 2.32, x0 + 3.55, line(0), width=1.1)
        if k > 1:
            hand(c, x0 + 3.85, line(0), "12.6 g", size="small", color=OK)
        if k > 2:
            hand(c, x0 + 0.3, line(1), "digits swapped, read again. 17 April, L.", color=OK)
        number(c, (x0 + 0.2, y0 + 0.2), k + 1, colour=ASK if k == 0 else OK)
        said(c, x0 + 0.55, y0 + 0.2, SAY[k])
