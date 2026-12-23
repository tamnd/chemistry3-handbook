"""P4, Chapter 6, fig:nev-summary-hidden. Three questions before the word steady, and where each no leads."""

from _p4_06 import BACK, FORWARD, FULL, card, lines, page, tint

from chb.figlib import figure

ROWS = ((("Does B leave much faster", "than it comes?"), ("follow A and B together,", "with the full equations")),
        (("Is the beginning over,", "a few stays of B?"), ("look at the beginning by itself:", "it shows how B grows")),
        (("Is the way back much", "faster than the way on?"), ("keep both doors:", "$k = k_1k_2/(k_{-1}+k_2)$")))


@figure("p4-06-summary-hidden", size=(FULL, 2.75), kind="map",
        alt="Three boxes with questions, one below the other. Does B leave much faster than it comes? If no: follow A and B together. Is the beginning over? If no: look at the beginning "
            "by itself. Is the way back much faster than the way on? If no: keep both doors, k1 k2 over the sum. After three times yes: the short way K times k2.")
def summary(c):
    page(c, FULL, 2.75)
    for i, (ask, tool) in enumerate(ROWS):
        y = 5.55 - 1.85 * i
        card(c, 0.2, y, 5.5, y + 1.3, color=FORWARD, fill=tint(FORWARD, 0.92))
        lines(c, 0.45, y + 0.87, *ask, step=0.46)
        c.arrow((5.55, y + 0.65), (7.15, y + 0.65), color=BACK, width=1.2)
        c.text((6.35, y + 0.7), "no", pos="above", gap=2, color=BACK)
        card(c, 7.2, y, 13.2, y + 1.3, color=BACK, fill=tint(BACK, 0.94))
        lines(c, 7.45, y + 0.87, *tool, step=0.46)
        c.arrow((2.85, y - 0.03), (2.85, y - 0.51), color=FORWARD, width=1.2)
        c.text((3.0, y - 0.27), "yes", pos="right", gap=2, color=FORWARD)
    card(c, 0.2, 0.2, 5.5, 1.3, color=FORWARD, fill="white")
    c.text((0.45, 0.75), "the short way is fair: $k = Kk_2$", pos="right", gap=0)
