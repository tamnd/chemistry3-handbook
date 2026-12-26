"""O2, Chapter 10, fig:dir-add-or-replace. The heights of two ends for benzene and bromine, and the step of cyclohexene as the ruler."""

from _o2 import page
from _o2_10 import CENTRE, GREY, OUT, Ring, axes, group, say

from chb.figlib import FULL, figure

H = 3.3
SWAP = (105.4 - 36.3) - (82.9 + 30.9)                                  # kJ/mol, from the heats of formation
ADD = 21.7 - (140.7 - 118.8)                                           # kJ/mol, an estimate
HEX = -140.7                                                           # kJ/mol, cyclohexene and bromine


@figure("o2-10-add-or-replace", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Heights in kJ/mol above benzene and bromine gas. The start is at 0. The product of addition, a ring with two CHBr corners and two double bonds, is at about 0, with a dashed line. "
            "Bromobenzene and HBr are at -45. Beside it, cyclohexene and bromine at 0 go down to the dibromide at -141.")
def ends(c):
    page(c, FULL, H)
    y = lambda e: 5.7 + e / 34
    c.path([(1.05, 0.9), (1.05, 7.9)], color="ink", width=0.8, arrow="->")
    say(c, 1.15, 8.05, "height in kJ/mol", pos="right")
    for e in (0, -50, -100, -150):
        c.segment((0.97, y(e)), (1.05, y(e)), color="ink", width=0.8)
        c.label((0.9, y(e)), f"{e}", pos="left", gap=0)
    lev = lambda x0, x1, e, colour, dash="solid": c.segment((x0, y(e)), (x1, y(e)), color=colour, width=2.2, dash=dash)
    lev(1.5, 3.3, 0, "ink")
    Ring(c, 1.95, y(0) + 0.85, 0.5)
    group(c, (2.65, y(0) + 0.85), "+")
    group(c, (3.05, y(0) + 0.85), "Br2")
    lev(4.6, 6.6, ADD, GREY, "dashed")
    r = Ring(c, 5.6, y(0) + 1.1, 0.5, ((3, 4), (5, 6)))
    r.guest(1, "Br", OUT)
    r.guest(2, "Br", OUT)
    say(c, 6.75, y(ADD), "add: about 0", pos="right", colour=GREY)
    lev(4.6, 6.6, SWAP, CENTRE)
    say(c, 6.75, y(SWAP), r"replace: $-45$", pos="right", colour=CENTRE)
    r = Ring(c, 5.0, y(SWAP) - 1.35, 0.5)
    r.guest(1, "Br", OUT)
    group(c, (5.75, y(SWAP) - 1.35), "+")
    group(c, (6.15, y(SWAP) - 1.35), "HBr")
    for e in (ADD, SWAP):
        c.path([(3.4, y(0)), (4.5, y(e))], color="ink", width=0.8, arrow="->")
    c.segment((9.35, 0.9), (9.35, 7.9), color="light", width=0.8)
    say(c, 11.4, 8.05, "the ruler: cyclohexene")
    lev(9.7, 11.3, 0, "ink")
    Ring(c, 10.1, y(0) + 0.85, 0.5, ((1, 2),))
    group(c, (10.8, y(0) + 0.85), "+")
    group(c, (11.2, y(0) + 0.85), "Br2")
    lev(11.6, 13.2, HEX, "ink")
    c.path([(11.35, y(0) - 0.05), (12.3, y(HEX) + 0.1)], color="ink", width=0.8, arrow="->")
    c.label((11.4, y(HEX)), f"{HEX:.0f}", pos="left", gap=0)
