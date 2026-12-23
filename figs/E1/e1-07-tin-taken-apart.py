"""E1, Chapter 7, fig:bak-tin-taken-apart. The three parts of a baking powder and their jobs (wikipediabakingpowder2026)."""

from _e1_07 import ACID, BASE, STARCH, heap, page

from chb.figlib import FULL, figure

H = 1.88
SODA, QUICK, SLOW = 30, (5, 12), (21, 26)                         # percent of the powder
REST = (100 - SODA - QUICK[1] - SLOW[1], 100 - SODA - QUICK[0] - SLOW[0])
assert REST == (32, 44) and (QUICK[0] + SLOW[0], QUICK[1] + SLOW[1]) == (26, 38)


@figure("e1-07-tin-taken-apart", size=(FULL, H), kind="drawing",
        alt="A tin of baking powder at the left, and three heaps: baking soda, about 30 percent, which gives the gas; dry acids, 26 to 38 percent, which start it; "
            "starch, the rest, which keeps the others dry.")
def tin_taken_apart(c):
    page(c, FULL, H, 1.07)
    c.rounded_rect(0.35, 1.2, 2.75, 5.0, 0.15, color="ink", width=1.2, fill="white")
    c.rounded_rect(0.25, 5.0, 2.85, 5.45, 0.1, color="ink", width=1.2, fill="light")
    c.text((1.55, 3.75), "baking")
    c.text((1.55, 3.25), "powder")
    c.text((1.55, 1.75), "example", color="mutedtext")
    c.arrow((3.05, 3.2), (3.85, 3.2), color="muted", width=1.4)
    for x, name, share, job, colour, w in ((5.4, "baking soda", "about 30%", "gives the gas", BASE, 2.5), (8.55, "dry acids", "26 to 38%", "start it", ACID, 2.5),
                                           (11.7, "starch", "the rest", "keeps them dry", STARCH, 2.6)):
        share = share.replace("%", r"\,\%")
        c.text((x, 5.55), name, color=colour)
        heap(c, x, 2.55, w, 1.75, colour, seed=round(x))
        c.segment((x - 1.45, 2.54), (x + 1.45, 2.54), color="muted", width=1.0)
        c.text((x, 1.95), share)
        c.text((x, 1.3), job, color="mutedtext")
