"""P5, Chapter 5, fig:hcl-along-across. Two dances of carbon dioxide and the way of their dipoles."""

from _p5_05 import FULL, GREY, SHAKE, TURN, atom, figure, page, say, says

H = 2.9


@figure("p5-05-dipole-along-dipole-across", size=(FULL, H), kind="molecule-3d",
        alt="Above, a straight molecule O, C, O. The two oxygen atoms go to the right and the carbon atom to the left. Beside it a double arrow along the axis: no needle. Below, the same molecule: the oxygen atoms go down and the carbon atom up. Beside it a double arrow across the axis, and a small circle with an arrow that goes round: with a needle.")
def draw(c):
    page(c, FULL, H)
    for y, across in ((5.5, False), (2.3, True)):
        c.segment((1.2, y), (5.2, y), color=GREY, width=2.4)
        for x, name in ((1.2, "O"), (3.2, "C"), (5.2, "O")):
            atom(c, x, y, name)
            s = -1 if name == "C" else 1
            if across:
                c.arrow((x, y - s * 0.38), (x, y - s * 1.0), color=SHAKE, width=1.6)
            else:
                c.arrow((x, y + 0.5) if s > 0 else (x, y + 0.5), (x + s * 0.7, y + 0.5), color=SHAKE, width=1.6)
        say(c, 6.6, y + 1.1, "the dipole swings", color="mutedtext")
    c.arrow((6.7, 5.5), (8.9, 5.5), color=TURN, width=2.0, both=True)
    say(c, 6.6, 4.75, "along the axis", color=TURN)
    c.arrow((7.1, 1.65), (7.1, 2.95), color=TURN, width=2.0, both=True)
    say(c, 6.6, 1.15, "across the axis", color=TURN)
    c.circle((9.1, 2.3), 0.55, color="light", width=0.8, dash="dashed")
    c.arrow((9.1, 2.3), (9.1 + 0.39, 2.3 + 0.39), color=TURN, width=2.0)
    c.arc((9.1, 2.3), 0.78, 60, 170, color=TURN, width=1.2)
    c.arrow((8.35, 2.5), (8.31, 2.3), color=TURN, width=1.2)
    say(c, 10.4, 5.7, "R and P,")
    say(c, 10.4, 5.25, "no needle")
    say(c, 10.4, 2.5, "R and P")
    say(c, 10.4, 2.05, "and a needle")
    says(c, 13.2, 0.3, "drawn, the motion much too large")
