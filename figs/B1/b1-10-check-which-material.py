"""B1, Chapter 10, fig:swe-which-material. Four cards with the links of a material."""

from _b1 import page
from _b1_10 import ALPHA, BETA, GREY, OTHER, panel, say, tag
from chb.figlib import FULL, figure

H = 2.55
CARDS = (("A", ALPHA, "along the chain: $\\alpha$-1,4", "no branches", 0), ("B", BETA, "along the chain: $\\beta$-1,4", "no branches", 0),
         ("C", ALPHA, "along the chain: $\\alpha$-1,4", "$\\alpha$-1,6 at each 13th unit", 13), ("D", ALPHA, "along the chain: $\\alpha$-1,4", "$\\alpha$-1,6 at each 25th unit", 25))


@figure("b1-10-check-which-material", size=(FULL, H), kind="drawing",
        alt="Four cards with a line of 40 dots for the units of a chain. A: links alpha-1,4 along the chain, no branches. B: links beta-1,4 along the chain, no branches. C: links alpha-1,4 along the chain, and a side chain with an alpha-1,6 link at about each 13th unit. D: the same, with a side chain at about each 25th unit.")
def f(c):
    page(c, FULL, H)
    for k, (letter, ink, along, side, every) in enumerate(CARDS):
        x, y = 0.1 + 6.7 * (k % 2), 3.35 if k < 2 else 0.1
        panel(c, x, y, x + 6.5, y + 3.0)
        tag(c, letter, x + 0.35, y + 2.6)
        say(c, x + 0.9, y + 2.6, along, ink, "right")
        say(c, x + 0.9, y + 2.05, side, OTHER if every else GREY, "right")
        dots = [(x + 0.35 + 0.148 * j, y + 0.55) for j in range(40)]
        c.segment(dots[0], dots[-1], color=ink, width=0.7)
        for p in dots:
            c.circle(p, 0.05, color=None, fill=ink)
        for j in range(every - 5, 40, every) if every else ():
            p = dots[j]
            q = [(p[0] + 0.105 * m, p[1] + 0.105 * m) for m in range(1, 9)]
            c.segment(p, q[0], color=OTHER, width=1.6)
            c.segment(q[0], q[-1], color=ink, width=0.7)
            for r in q:
                c.circle(r, 0.05, color=None, fill=ink)
