"""B2, Chapter 11, fig:mtc-shuttles. Two ways for the electrons of an outer tray."""

from _b2_11 import ELECTRON, PROTON, bend, machine, page, say, tray, wall
from chb.figlib import FULL, figure

H = 3.2


@figure("b2-11-two-shuttles", size=(FULL, H), kind="drawing",
        alt="A wall with two ways, outside above and inside below. Left: outside, a full NADH tray gives its electrons to oxaloacetate, which "
            "becomes malate; malate goes through the wall, and inside it loads an NADH. Right: outside, a full NADH tray loads glycerol 3-phosphate; "
            "this gives the electrons to a flavin in the wall, and the flavin loads the square tray Q in the wall. Nothing goes to the inside.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.35, 3.35, 4.65)
    say(c, 0.3, 7.7, r"\textbf{outside}", "right")
    say(c, 0.3, 0.45, r"\textbf{inside}", "right")
    tray(c, 1.2, 6.3, True, False, 0.38, "")
    say(c, 1.2, 5.65, "NADH")
    c.arrow((1.8, 6.3), (3.0, 6.3), color=ELECTRON, width=1.8)
    say(c, 3.7, 6.3, "malate")
    machine(c, 3.0, 3.0, 4.4, 5.0)
    c.arrow((3.7, 5.9), (3.7, 2.15), color=ELECTRON, width=1.8)
    say(c, 3.7, 1.75, "malate")
    c.arrow((4.4, 1.75), (5.4, 1.75), color=ELECTRON, width=1.8)
    tray(c, 6.0, 1.75, True, False, 0.38, "")
    say(c, 6.0, 1.1, "NADH")
    say(c, 2.2, 1.1, "worth ten H⁺", color=PROTON)
    c.segment((7.0, 1.0), (7.0, 7.3), color="light", width=0.8, dash="dashed")
    tray(c, 8.2, 6.3, True, False, 0.38, "")
    say(c, 8.2, 5.65, "NADH")
    c.arrow((8.8, 6.3), (9.65, 6.3), color=ELECTRON, width=1.8)
    say(c, 11.35, 6.3, "glycerol 3-phosphate")
    machine(c, 9.3, 3.7, 10.9, 5.2, "flavin")
    bend(c, (10.9, 5.95), (10.35, 5.25), 0.1, ELECTRON, 1.8)
    c.arrow((10.95, 4.05), (11.75, 4.05), color=ELECTRON, width=1.8)
    tray(c, 12.25, 4.0, True, True, 0.38, "")
    say(c, 12.25, 2.95, "Q in the wall")
    say(c, 10.2, 1.1, "worth six H⁺", color=PROTON)
    say(c, 10.2, 1.75, "nothing goes to the inside")
