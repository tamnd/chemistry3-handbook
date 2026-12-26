"""P5, Chapter 5, fig:hcl-floor. R(1) and P(1) start from one rung: their difference is a piece of the upper ladder."""

from _p5_05 import FULL, STATE0, STATE1, TURN, figure, jump, ladder, measured_places, page, say, says

H = 3.0


@figure("p5-05-pairs-with-one-floor", size=(FULL, H), kind="energy-profile",
        alt="Two arrows start from the level J = 1 of the lower ladder. P(1) with 2865.10 ends on J = 0 of the upper ladder and R(1) with 2925.91 on J = 2. A double arrow between the upper levels 0 and 2 says: the difference, 60.81.")
def draw(c):
    page(c, FULL, H)
    at = measured_places()
    low = ladder(c, 2.0, 9.2, 0.9, 0.31, range(3), STATE0)
    up = ladder(c, 2.0, 9.2, 5.2, 0.30, range(3), STATE1)
    say(c, 1.85, low(1), "$v = 0$", pos="left", color=STATE0)
    say(c, 1.85, up(1), "$v = 1$", pos="left", color=STATE1)
    jump(c, 3.4, low(1), up(0), "P")
    jump(c, 6.6, low(1), up(2), "R")
    say(c, 3.55, 3.9, f"P(1): {at['P', 1]:.2f}")
    say(c, 6.75, 3.9, f"R(1): {at['R', 1]:.2f}")
    c.arrow((10.75, up(0) + 0.03), (10.75, up(2) - 0.03), color=TURN, width=1.6, both=True)
    d = at["R", 1] - at["P", 1]
    assert f"{d:.2f}" == "60.81"
    say(c, 10.95, up(1) + 0.2, f"{d:.2f}", color=TURN)
    say(c, 10.95, up(1) - 0.3, r"$= 6\tilde B_1$", color=TURN)
    say(c, 13.2, 1.5, "one floor", pos="left", color=STATE0)
    says(c, 13.3, 0.25, "measured, in cm⁻¹; the gap is not to scale")
