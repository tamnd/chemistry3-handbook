"""B2, Chapter 10, fig:rsp-one-too-early. One electron in the wrong place, and two enzymes that clean up."""

from _b2_10 import BODY, ELECTRON, GREY, OXYGEN, SMALL, bend, electron, lines, machine, page, say, tray, two, water
from chb.figlib import FULL, figure

H = 2.6


@figure("b2-10-one-electron-too-early", size=(FULL, H), kind="drawing",
        alt="From left to right. An electron leaves a carrier too early and meets an oxygen molecule: it becomes superoxide, with one lone electron. "
            "Two superoxides and two hydrogen ions go to a first enzyme, superoxide dismutase, and become hydrogen peroxide and oxygen. Two hydrogen "
            "peroxides go to a second enzyme, catalase, and become two water molecules and oxygen.")
def draw(c):
    page(c, FULL, H)
    tray(c, 1.2, 5.2, True, True, 0.34, "")
    say(c, 1.2, 5.85, "a full carrier")
    two(c, 1.2, 2.6, 0.26, False)
    say(c, 1.2, 1.95, r"$\mathrm{O_2}$")
    bend(c, (1.45, 4.8), (1.45, 3.05), 0.25, ELECTRON, 1.6)
    say(c, 1.95, 3.9, r"one $\mathrm{e^-}$", "right", ELECTRON)
    c.arrow((2.1, 2.6), (3.2, 2.6), width=1.4)
    two(c, 4.1, 2.6, 0.26, False)
    electron(c, 4.75, 2.95, 0.1)
    say(c, 4.1, 1.95, "superoxide")
    c.arrow((4.95, 2.6), (6.1, 2.6), width=1.4)
    machine(c, 5.0, 3.6, 7.9, 4.7, "", 0.85)
    lines(c, 6.45, 4.37, ("superoxide", "dismutase"), size=SMALL, line=0.4)
    c.segment((6.45, 3.55), (5.6, 2.7), color=BODY, width=1.0)
    for s in (-1, 1):
        c.circle((7.05 + s * 0.31, 2.6), 0.26, fill=OXYGEN, color=OXYGEN)
        c.circle((7.05 + s * 0.68, 2.6 + s * 0.2), 0.15, fill="white", color=GREY, width=1.0)
    say(c, 7.05, 1.95, r"$\mathrm{H_2O_2}$")
    say(c, 7.05, 1.45, r"and $\mathrm{O_2}$", size=SMALL)
    c.arrow((8.05, 2.6), (10.2, 2.6), width=1.4)
    machine(c, 8.35, 3.6, 10.6, 4.7, "", 0.85)
    say(c, 9.47, 4.15, "catalase", size=SMALL)
    c.segment((9.47, 3.55), (9.2, 2.7), color=BODY, width=1.0)
    water(c, 11.3, 2.65, 0.26, False)
    say(c, 11.3, 1.95, "water")
    say(c, 11.3, 1.45, r"and $\mathrm{O_2}$", size=SMALL)
    say(c, 6.79, 0.6, "nobody gets work out of these falls: it all ends as heat", color="mutedtext")
