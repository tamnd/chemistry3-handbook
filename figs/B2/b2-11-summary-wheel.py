"""B2, Chapter 11, fig:mtc-summary. The chapter in one picture: a wall, a crowd, a wheel."""

from _b2_11 import CARBON, ELECTRON, OXYGEN, PHOSPHATE, PROTON, SMALL, TURN, adp, atp, machine, page, phosphate, proton, round_arrow, say, wall, wheel
from chb.figlib import FULL, figure

H = 3.3


@figure("b2-11-summary-wheel", size=(FULL, H), kind="drawing",
        alt="A wall from left to right, outside above and inside below. At the left stand three pumps with blue electrons that run from food to "
            "oxygen, and arrows that lift hydrogen ions to the crowd outside. At the right the ions come back through the wheel, whose head hangs "
            "into the inside, and ATP leaves the head. Three captions: the chain lifts H+, H+ turns the ring, the shaft opens the pockets.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.35, 4.4, 5.6)
    for x, w in ((1.3, "I"), (3.2, "III"), (5.1, "IV")):
        machine(c, x - 0.45, 4.05, x + 0.45, 5.95)
        c.arrow((x + 0.17, 3.7), (x + 0.17, 6.45), color=PROTON, width=2.0)
        say(c, x - 0.2, 5.0, r"\textbf{" + w + "}", size=SMALL)
    c.path([(0.5, 3.2), (0.95, 4.35), (1.3, 4.45), (3.2, 4.45), (5.1, 4.45), (5.45, 4.35), (5.95, 3.2)], color=ELECTRON, width=1.8, arrow="->")
    say(c, 0.75, 2.85, "food", color=CARBON)
    say(c, 6.05, 2.85, "oxygen", color=OXYGEN)
    say(c, 3.2, 3.35, "electrons fall", color=ELECTRON)
    wheel(c, 9.2, 5.0, 1.0)
    for u, v in ((0.5, 7.0), (1.3, 7.3), (2.2, 6.85), (3.1, 7.3), (4.1, 6.9), (5.0, 7.35), (5.9, 6.75), (6.8, 7.25), (7.6, 6.7),
                 (8.4, 7.3), (9.3, 6.75), (11.1, 7.2), (12.0, 6.7), (12.8, 7.2)):
        proton(c, u, v)
    say(c, 0.3, 7.95, r"\textbf{outside:} the crowd", "right")
    say(c, 0.3, 0.4, r"\textbf{inside}", "right")
    round_arrow(c, 9.2, 5.75, 0.5, 150, 30, width=2.2)
    c.arrow((10.2, 7.0), (10.2, 5.75), color=PROTON, width=2.0)
    c.arrow((9.98, 4.15), (9.98, 3.3), color=PROTON, width=2.0)
    adp(c, 7.0, 1.9, 0.28, "")
    phosphate(c, 7.5, 1.8, 0.09, "")
    say(c, 7.15, 1.35, "ADP and phosphate", size=SMALL)
    c.arrow((7.6, 2.15), (8.15, 2.4), color=PHOSPHATE, width=1.6)
    c.arrow((11.1, 2.45), (11.75, 2.2), color=PHOSPHATE, width=1.6)
    atp(c, 12.15, 1.95, 0.36, "")
    say(c, 12.15, 1.35, "ATP")
    say(c, 11.0, 5.0, "H⁺ turns the ring", "right", TURN)
    say(c, 11.0, 3.9, "the shaft opens", "right", TURN)
    say(c, 11.0, 3.45, "the pockets", "right", TURN)
    say(c, 3.2, 2.0, "the chain lifts H⁺", color=PROTON)
