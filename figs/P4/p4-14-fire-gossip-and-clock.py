"""P4, Chapter 14, fig:osc-fire. Three things that help themselves and one that does not."""

from _p4_14 import BACK, FORMED, FULL, GREY, HIDDEN, card, page, tint

from chb.figlib import figure

THREE = (("a fire", "one match lights", "the next two", BACK), ("a rumour", "one who knows", "tells two more", FORMED),
         ("a yeast cell", "one cell", "becomes two", HIDDEN), ("a candle", "one flame", "stays one flame", GREY))


@figure("p4-14-fire-gossip-and-clock", size=(FULL, 2.2), kind="drawing",
        alt="Four cards. In a fire one match lights the next two, one who knows a rumour tells two more, and one yeast cell becomes two: in these "
            "cards the dots go from 1 to 2 to 4. In the last card a candle has one flame that stays one flame: one dot, one dot, one dot.")
def four(c):
    page(c, FULL, 2.2)
    for i, (name, one, two, colour) in enumerate(THREE):
        x = 0.1 + 3.35 * i
        card(c, x, 0.15, x + 3.2, 5.4, colour, tint(colour, 0.95))
        c.text((x + 1.6, 5.02), name, pos="center", color=colour)
        for j, n in enumerate((1, 2, 4) if i < 3 else (1, 1, 1)):
            for k in range(n):
                q = (x + 0.6 + j, 3.2 + (k - (n - 1) / 2) * 0.75)
                c.circle(q, 0.2, width=0.9, color=colour, fill=tint(colour, 0.35))
                if j:
                    m = max(1, n // 2)
                    p = (x + 0.6 + j - 1, 3.2 + (k * m // n - (m - 1) / 2) * 0.75)
                    c.segment((p[0] + 0.23, p[1] + 0.12 * (q[1] - p[1])), (q[0] - 0.23, q[1] - 0.12 * (q[1] - p[1])), color=colour, width=0.7)
        c.text((x + 1.6, 1.05), one, pos="center")
        c.text((x + 1.6, 0.6), two, pos="center")
