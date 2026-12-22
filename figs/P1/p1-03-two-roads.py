"""P1, Chapter 3, fig:lim-two-roads. Two ways to find the limiting reactant, for glass 2."""

from _p1_03 import ACID, BEND, SODA, SODA_G, molar

from chb.figlib import FULL, figure, tint

SODA_Q, ACID_Q = SODA_G / molar("NaHCO3") / 3, 1.0 / molar("C6H8O7")
assert (round(SODA_Q, 5), round(ACID_Q, 5), round(BEND, 3)) == (0.00794, 0.00520, 1.525)

ALT = ("Two paths from the same start, 2.00 g of soda and 1.00 g of acid, to the same end, the acid runs out. The upper "
       "path asks how often each can feed the reaction: soda 0.00794 mol, acid 0.00520 mol. The lower path asks how "
       "much acid the soda needs: 1.525 g, and there is 1.00 g.")


@figure("p1-03-two-roads", size=(FULL, 1.9), alt=ALT, kind="map")
def two_roads(c):
    def card(x, y, w, h, lines, colour="ink", share=0.94):
        c.rounded_rect(x, y - h / 2, x + w, y + h / 2, 0.12, width=0.9, color=colour, fill=tint(colour, share))
        for i, (words, hue) in enumerate(lines):
            c.text((x + w / 2, y + 0.5 * ((len(lines) - 1) / 2 - i)), words, color=hue)
    card(0, 0, 2.7, 1.4, [("2.00 g soda", SODA), ("1.00 g acid", ACID)])
    card(4.0, 1.25, 5.7, 1.9, [("How often can each feed it?", "ink"), ("soda: 0.00794 mol", SODA),
                               ("acid: 0.00520 mol", ACID)])
    card(4.0, -1.25, 5.7, 1.9, [("How much acid does the soda need?", "ink"), ("needed: 1.525 g", "ink"),
                                ("there is: 1.00 g", ACID)])
    card(11.0, 0, 2.7, 1.4, [("the acid", ACID), ("runs out", ACID)], ACID, 0.88)
    for y in (1.25, -1.25):
        c.arrow((2.8, 0.3 * y), (3.9, y))
        c.arrow((9.8, y), (10.9, 0.3 * y))
