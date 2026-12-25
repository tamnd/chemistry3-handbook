"""M1, Chapter 9, fig:cop-four-steps. Two ends and two monomers make four steps, each with its own constant."""

from _m1_09 import GREY, ONE, TWO, bead, page, string, words
from chb.figlib import FULL, figure


@figure("m1-09-four-growth-steps", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four rows. A chain with the end A takes A with the constant k 1 1 or B with the constant k 1 2. A chain with the end B takes B with the constant k 2 2 or A with the constant k 2 1. After each step the new unit is the end.")
def four_growth_steps(c):
    page(c, FULL, 2.75)
    def grow(y, last, new, k, own):
        text = "ab" + last
        string(c, [(0.75 + 0.34 * j, y) for j in range(3)], text, r=0.13, width=1.0)
        bead(c, (0.75 + 0.34 * 3 + 0.02, y), "*", r=0.07)
        c.segment((0.25, y), (0.62, y), color="ink", width=1.0, dash="dotted")
        words(c, 2.35, y, "$+$")
        bead(c, (2.85, y), new, r=0.13)
        c.arrow((3.45, y), (5.35, y), color="ink", width=1.1)
        words(c, 4.4, y + 0.33, k)
        string(c, [(6.25 + 0.34 * j, y) for j in range(4)], text + new, r=0.13, width=1.0)
        bead(c, (6.25 + 0.34 * 4 + 0.02, y), "*", r=0.07)
        c.segment((5.75, y), (6.12, y), color="ink", width=1.0, dash="dotted")
        words(c, 8.25, y, "the end takes its own kind" if own else "the end takes the other kind", pos="right", colour=ONE if last == "a" else TWO)
    for y, last, new, k, own in ((6.15, "a", "a", "$k_{11}$", True), (5.0, "a", "b", "$k_{12}$", False), (3.1, "b", "b", "$k_{22}$", True), (1.95, "b", "a", "$k_{21}$", False)):
        grow(y, last, new, k, own)
    c.segment((0.2, 4.05), (13.2, 4.05), color="light", width=0.9)
    bead(c, (0.75, 0.75), "*", r=0.07)
    words(c, 1.05, 0.75, "the electron without a partner: here the chain grows", pos="right", colour=GREY)
