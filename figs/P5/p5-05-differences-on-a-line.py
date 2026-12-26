"""P5, Chapter 5, fig:hcl-straight. The measured differences against J + 1/2."""

from _p5 import invented, measured
from _p5_05 import FULL, LIGHT, STATE0, STATE1, Frame, base, figure, measured_places, page, say, says, side

H = 3.4


@figure("p5-05-differences-on-a-line", size=(FULL, H), kind="graph",
        alt="The differences of pairs of lines against J plus one half, from 0 to 10. Nine filled points of the lower ladder rise from 63 to 393 on a line. Eight open rings of the upper ladder rise from 61 to 342 on a line that is a little less steep.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 10), (0, 420), (1.3, 1.25, 12.6, 7.6))
    at = measured_places()
    base(c, f, "", range(0, 11))
    side(c, f, "difference in cm⁻¹", range(0, 401, 100))
    for b, colour, dash in ((LIGHT[1], STATE0, "solid"), (LIGHT[2], STATE1, "dashed")):
        c.segment(f(0, 0), f(10, 40 * b), color=colour, width=1.2, dash=dash)
    invented(c, [f(j + 0.5, at["R", j] - at["P", j]) for j in range(1, 9)], STATE1, 0.1)
    measured(c, [f(j + 0.5, at["R", j - 1] - at["P", j + 1]) for j in range(1, 10)], STATE0, 0.09)
    say(c, 6.0, 5.9, "lower ladder", pos="left", color=STATE0)
    say(c, 6.0, 5.45, r"slope $4\tilde B_0$", pos="left", color=STATE0)
    say(c, 9.7, 4.0, "upper ladder", color=STATE1)
    say(c, 9.7, 3.55, r"slope $4\tilde B_1$", color=STATE1)
    say(c, 12.9, 0.45, r"$J + \tfrac12$", pos="left")
    says(c, 1.2, 0.45, "measured", pos="right")
