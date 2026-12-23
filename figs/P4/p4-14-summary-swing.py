"""P4, Chapter 14, fig:osc-summary. The three things that a swing needs."""

from _p4_14 import BRAKE, FORWARD, FULL, HIDDEN, ball, card, frame, lines, noyes, page, stops, tint, trace

from chb.figlib import figure


@figure("p4-14-summary-swing", size=(FULL, 2.8), kind="drawing",
        alt="Three cards. Far from rest: a ball high on a slope. Something helps itself: a ball X with an arrow back to itself. A brake that comes late: a "
            "ball B with a line that ends in a bar at X. Under the cards a signal swings with equal peaks.")
def three(c):
    page(c, FULL, 2.8)
    for i, (words, colour) in enumerate((("far from rest", FORWARD), ("something helps itself", HIDDEN), ("a brake that comes late", BRAKE))):
        x = 0.1 + 4.5 * i
        card(c, x, 2.7, x + 4.25, 6.9, colour, tint(colour, 0.96))
        c.text((x + 2.12, 3.05), words, pos="center", color=colour)
    c.path([(0.6 + 0.1 * k, 3.7 + 2.5 * (1 - k / 34) ** 2) for k in range(33)], color=FORWARD, width=1.4)
    c.circle((1.05, 6.1), 0.24, width=0.9, color=FORWARD, fill=tint(FORWARD, 0.5))
    c.path([(1.5, 5.75), (2.3, 4.9)], width=1.3, color=FORWARD, arrow="->")
    ball(c, 6.7, 4.4, "\\mathrm{X}", HIDDEN, 0.45)
    c.path([(6.4, 4.95), (5.9, 5.8), (6.7, 6.3), (7.5, 5.8), (7.0, 4.95)], color=HIDDEN, width=1.2, arrow="->", smooth=True)
    ball(c, 9.9, 4.3, "\\mathrm{X}", HIDDEN, 0.45)
    ball(c, 12.4, 4.3, "\\mathrm{B}", BRAKE, 0.45)
    c.path([(10.1, 4.9), (11.1, 5.9), (12.2, 4.9)], color="muted", width=1.2, arrow="->", smooth=True)
    c.text((11.15, 6.2), "later", pos="center", color="muted")
    stops(c, [(11.8, 4.3), (10.5, 4.3)])
    run = noyes(1.0, 0.0396, 0.3, 48, 20)
    f = frame(c, (0, 36), (0, 0.34), (0.7, 0.75, 12.9, 2.1))
    f.axes("t", "", "", "", xticks=(), yticks=(), over=0.15)
    trace(c, f, [r[0] - 11 for r in run if 11 <= r[0] <= 47], [r[2] for r in run if 11 <= r[0] <= 47], color=HIDDEN, width=1.4)
