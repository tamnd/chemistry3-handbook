"""P5, Chapter 5, fig:hcl-ceiling. R(0) and P(2) end on one rung: their difference is a piece of the lower ladder."""

from _p5_05 import FULL, STATE0, STATE1, TURN, figure, jump, ladder, measured_places, page, say, says

H = 3.0


@figure("p5-05-pairs-with-one-ceiling", size=(FULL, H), kind="energy-profile",
        alt="Two arrows end on the level J = 1 of the upper ladder. R(0) with 2906.25 starts from J = 0 of the lower ladder and P(2) with 2843.63 from J = 2. A double arrow between the lower levels 0 and 2 says: the difference, 62.62.")
def draw(c):
    page(c, FULL, H)
    at = measured_places()
    low = ladder(c, 2.0, 9.2, 0.9, 0.31, range(3), STATE0)
    up = ladder(c, 2.0, 9.2, 5.4, 0.30, range(3), STATE1)
    say(c, 1.85, low(1), "$v = 0$", pos="left", color=STATE0)
    say(c, 1.85, up(1), "$v = 1$", pos="left", color=STATE1)
    jump(c, 3.4, low(2), up(1), "P")
    jump(c, 6.6, low(0), up(1), "R")
    say(c, 3.55, 4.2, f"P(2): {at['P', 2]:.2f}")
    say(c, 6.75, 4.2, f"R(0): {at['R', 0]:.2f}")
    c.segment((10.45, low(0)), (11.0, low(0)), color="light", width=0.8, dash="dotted")
    c.arrow((10.75, low(0) + 0.03), (10.75, low(2) - 0.03), color=TURN, width=1.6, both=True)
    d = at["R", 0] - at["P", 2]
    assert f"{d:.2f}" == "62.62"
    say(c, 10.95, low(1) + 0.2, f"{d:.2f}", color=TURN)
    say(c, 10.95, low(1) - 0.3, r"$= 6\tilde B_0$", color=TURN)
    say(c, 13.2, 6.05, "one ceiling", pos="left", color=STATE1)
    says(c, 13.3, 0.25, "measured, in cm⁻¹; the gap is not to scale")
