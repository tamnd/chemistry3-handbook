"""B2, Chapter 10, fig:rsp-four-stations. The four machines, the two carriers and the ways of the electrons."""

from _b2_10 import BODY, ELECTRON, OXYGEN, Q, WATER, cyt, machine, page, rect, say, tint, tray, two, wall, water
from chb.figlib import FULL, figure

H = 3.2


@figure("b2-10-four-stations", size=(FULL, H), kind="drawing",
        alt="A wall from left to right, outside above and inside below. Complex I has an arm that hangs into the inside. There NADH gives its "
            "electrons. Complex II sits low in the wall and takes them from succinate. Both send blue arrows to a square tray Q in the wall. From Q "
            "the way goes to Complex III, over the round cytochrome c on the outer face to Complex IV, and there to oxygen, which becomes water.")
def draw(c):
    page(c, FULL, H)
    wall(c, 0.2, 13.35, 3.7, 5.0)
    machine(c, 0.8, 1.5, 1.75, 4.2)
    machine(c, 0.8, 3.45, 3.1, 5.3)
    rect(c, 0.83, 3.3, 1.71, 3.9, tint(BODY, 0.8))
    c.segment((0.8, 3.1), (0.8, 4.0), color=BODY, width=1.4)
    machine(c, 4.1, 2.75, 5.2, 4.25, "II")
    machine(c, 7.2, 3.2, 8.75, 5.75, "III")
    machine(c, 10.7, 3.25, 12.35, 5.6, "IV")
    say(c, 2.1, 4.75, r"\textbf{I}")
    tray(c, 2.75, 1.95, True, False, 0.32, "NADH")
    c.arrow((2.38, 1.95), (1.5, 1.95), color=ELECTRON, width=1.6)
    c.path([(1.28, 2.1), (1.28, 4.35), (3.2, 4.35)], color=ELECTRON, width=1.6)
    c.arrow((3.2, 4.35), (5.55, 4.62), color=ELECTRON, width=1.6)
    tray(c, 5.98, 4.35, True, True, 0.36, "")
    say(c, 5.98, 3.45, "Q")
    say(c, 4.65, 1.6, "succinate")
    c.arrow((4.65, 1.95), (4.65, 2.68), color=ELECTRON, width=1.6)
    c.arrow((5.0, 3.9), (5.6, 4.15), color=ELECTRON, width=1.6)
    c.arrow((6.4, 4.35), (7.15, 4.35), color=ELECTRON, width=1.6)
    cyt(c, 9.72, 5.45, True, 0.36)
    say(c, 9.72, 6.25, r"cytochrome \textit{c}")
    c.arrow((8.5, 5.3), (9.32, 5.45), color=ELECTRON, width=1.6)
    c.arrow((10.12, 5.45), (10.95, 5.2), color=ELECTRON, width=1.6)
    two(c, 10.55, 2.1, 0.2, False)
    say(c, 10.55, 1.5, r"$\mathrm{O_2}$")
    c.arrow((10.8, 2.4), (11.25, 3.2), color=OXYGEN, width=1.4)
    c.arrow((11.8, 3.2), (12.25, 2.45), color=WATER, width=1.4)
    water(c, 12.45, 2.15, 0.2, False)
    say(c, 12.45, 1.5, "water")
    say(c, 0.3, 7.3, r"\textbf{outside}", "right")
    say(c, 0.3, 0.55, r"\textbf{inside}", "right")
    say(c, 13.3, 0.55, "blue: the way of the electrons", "left", ELECTRON)
