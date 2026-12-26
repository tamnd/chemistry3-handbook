"""P5, Chapter 5, fig:hcl-bend. What the straight line leaves of the differences of the lower ladder."""

from _p5 import measured
from _p5_05 import FULL, LIGHT, STATE0, TURN, Frame, figure, measured_places, page, say, says, side

H = 3.0


@figure("p5-05-slopes-that-bend", size=(FULL, H), kind="graph",
        alt="The rest of the differences after the straight line is taken away, against J plus one half. Nine points lie at zero first and then fall faster and faster, down to minus 3.6 at 9.5. A curve goes through them. A dashed line at zero is marked: a stiff molecule.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 10), (-4.2, 0.4), (1.3, 0.55, 12.6, 6.3))
    at, b0, d = measured_places(), LIGHT[1], LIGHT[3]
    side(c, f, "what is left, in cm⁻¹", (-4, -3, -2, -1, 0))
    c.arrow(f(0, 0), f(10, 0) + (0.3, 0), width=0.8)
    for t in range(1, 11):
        c.tick(f(t, 0), (0, 1))
        say(c, *(f(t, 0) + (0, 0.27)), str(t), pos="center", size="footnotesize")
    say(c, 12.9, 6.65, r"$J + \tfrac12$", pos="left")
    c.path([f(x / 20, -8 * d * (x / 20) ** 3) for x in range(0, 200)], color=TURN, width=1.3)
    measured(c, [f(j + 0.5, at["R", j - 1] - at["P", j + 1] - 4 * b0 * (j + 0.5)) for j in range(1, 10)], STATE0, 0.09)
    say(c, 12.8, 5.2, "a stiff molecule would stay at zero", pos="left", color="mutedtext")
    say(c, 9.3, 2.4, r"$-8\tilde D\,(J + \tfrac12)^3$", pos="left", color=TURN)
    says(c, 1.6, 0.6, "measured, minus a straight line", pos="right")
