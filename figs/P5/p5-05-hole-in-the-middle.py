"""P5, Chapter 5, fig:hcl-hole. The photon brings one packet of turn, so J cannot stay as it is."""

from _p5 import photon
from _p5_05 import FULL, LOST, P_COLOUR, R_COLOUR, SHAKE, STATE0, STATE1, TURN, cross, figure, jump, molecule, page, say, says

H = 2.75


@figure("p5-05-hole-in-the-middle", size=(FULL, H), kind="energy-profile",
        alt="Left, a photon with a small round arrow, one packet of turn, comes to a molecule of hydrogen chloride. Right, the level J = 1 of the lower ladder and the levels 0, 1 and 2 of the upper one. A dashed arrow goes to J = 0: the packet turns the other way. A solid arrow goes to J = 2: the packet is added. A grey arrow to J = 1 is crossed out: the packet would be left over.")
def draw(c):
    page(c, FULL, H)
    photon(c, (0.3, 4.6), (2.7, 4.6), SHAKE, waves=5, height=0.16, width=1.4)
    c.arc((1.35, 5.35), 0.27, 20, 320, color=TURN, width=1.4)
    c.arrow((1.52, 5.13), (1.63, 5.27), color=TURN, width=1.4)
    say(c, 1.8, 5.35, "one packet of turn", color=TURN)
    say(c, 0.3, 3.95, "one step of shaking", color=SHAKE)
    molecule(c, 3.75, 4.6, "H", "Cl", 0.9, 0)
    ys, ups = 0.85, {0: 3.95, 1: 4.65, 2: 6.0}
    c.segment((6.1, ys), (12.2, ys), color=STATE0, width=1.5)
    say(c, 12.3, ys, "$J = 1$")
    say(c, 6.0, ys, "$v = 0$", pos="left", color=STATE0)
    for j, y in ups.items():
        c.segment((6.1, y), (12.2, y), color=STATE1, width=1.5)
        say(c, 12.3, y, f"$J = {j}$")
    say(c, 6.0, 5.1, "$v = 1$", pos="left", color=STATE1)
    jump(c, 6.8, ys, ups[0], "P")
    jump(c, 11.0, ys, ups[2], "R")
    c.arrow((9.0, ys), (9.0, ups[1]), color=LOST, width=1.4, dash="dash dot")
    cross(c, 9.0, 2.7, 0.24, width=2.2)
    say(c, 6.95, 1.75, "one turn less", color=P_COLOUR)
    say(c, 9.3, 2.7, "left over?", color="mutedtext")
    say(c, 11.15, 1.75, "one turn", color=R_COLOUR)
    say(c, 11.15, 1.35, "more", color=R_COLOUR)
    says(c, 13.3, 0.25, "drawn, not to scale")
