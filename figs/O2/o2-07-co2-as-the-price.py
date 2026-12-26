"""O2, Chapter 7, fig:ald-price. One joining step with two acetyl groups, and with a malonyl group."""

from _o2_07 import FULL, RIGHT, WRONG, figure, page, say

H = 2.35
ONE = 0.105


@figure("o2-07-co2-as-the-price", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two pictures with one axis of energy. Left, two acetyl groups and, 28 kJ/mol higher, the chain with four carbon atoms. Right, an acetyl and a malonyl group and, 4 kJ/mol lower, the chain with four carbon atoms and carbon dioxide.")
def price(c):
    page(c, FULL, H)
    zero = 1.75
    c.path([(0.35, 0.5), (0.35, 5.6)], color="ink", width=0.9, arrow="->")
    say(c, 0.55, 5.6, "energy", "mutedtext", "right")
    c.segment((7.0, 0.5), (7.0, 5.3), color="light", width=0.8)
    for x, start, end, change, colour, words in ((0.8, ("acetyl", "and acetyl"), ("four carbons",), 28.3, WRONG, "28 kJ/mol up"),
                                                 (7.4, ("acetyl", "and malonyl"), ("four carbons", "and CO$_2$"), -3.8, RIGHT, "4 kJ/mol down")):
        y = zero + ONE * change
        c.segment((x, zero), (x + 2.2, zero), color="ink", width=2.2)
        c.segment((x + 3.5, y), (x + 5.7, y), color="ink", width=2.2)
        c.segment((x + 2.2, zero), (x + 3.5, zero), color="light", width=0.8, dash="dashed")
        c.path([(x + 3.85, zero), (x + 3.85, y + (0.06 if change < 0 else -0.06))], color=colour, width=1.7, arrow="->")
        for j, t in enumerate(start):
            say(c, x + 1.1, zero + 0.77 - 0.42 * j, t)
        for j, t in enumerate(end):
            say(c, x + 4.6, y + (0.35 if change > 0 else -0.35 - 0.42 * j), t)
        if change > 0:
            say(c, x + 4.05, (zero + y) / 2, words, colour, "right")
        else:
            say(c, x + 4.6, zero + 0.35, words, colour)
