"""P6, Chapter 3, fig:prt-two-roads. From the levels to the energy over the shares and over the sums."""

from _p6_03 import ENERGY, FACTOR, FULL, WAY, arrow, card, mole, page, words

from chb.figlib import figure


@figure("p6-03-two-roads-to-the-energy", size=(FULL, 2.7), kind="map",
        alt="On the left a box with two levels 1 kJ/mol apart. The upper road goes to the shares 0.599 and 0.401 "
            "and to the mean. The lower road goes to the sums 1.6688 at 299 K and 1.6706 at 301 K and to the slope "
            "of the logarithm. Both end at 401 J/mol.")
def f(c):
    page(c, FULL, 2.7)
    up = mole(300)[1]
    low, high = mole(299)[0], mole(301)[0]
    assert (round(1 - up, 3), round(up, 3)) == (0.599, 0.401) and (round(low, 4), round(high, 4)) == (1.6688, 1.6706), (low, high)
    card(c, 0.3, 2.35, 2.8, 4.45, "", k=0.95)
    for y in (2.8, 3.75):
        c.segment((0.6, y), (1.5, y), width=1.2)
    words(c, 1.65, 3.27, "1 kJ/mol")
    words(c, 1.55, 4.1, "levels")
    card(c, 3.9, 4.5, 7.2, 6.0, ("shares at 300 K", "0.599 and 0.401"), color=WAY)
    card(c, 8.2, 4.5, 10.3, 6.0, ("mean",), color=WAY)
    card(c, 3.9, 0.8, 7.2, 2.3, (f"299 K: {low:.4f}", f"301 K: {high:.4f}"), color=FACTOR)
    card(c, 8.2, 0.8, 10.3, 2.3, ("slope", "of $\\ln q$"), color=FACTOR)
    card(c, 11.0, 2.75, 13.2, 4.05, "401 J/mol", color=ENERGY, width=1.2)
    for p, q in (((2.5, 4.55), (3.8, 5.2)), ((2.5, 2.25), (3.8, 1.6)), ((7.3, 5.25), (8.1, 5.25)), ((7.3, 1.55), (8.1, 1.55)),
                 ((10.4, 5.0), (11.6, 4.15)), ((10.4, 1.8), (11.6, 2.65))):
        arrow(c, p, q)
    words(c, 7.0, 6.4, "over the shares", color=WAY)
    words(c, 7.0, 0.4, "over the sums", color=FACTOR)
