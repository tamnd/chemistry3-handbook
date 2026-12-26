"""P5, Chapter 13, fig:sky-wrong-lid. Two forecasts for the light over ice as cold as the air above it, and what was measured."""

from _p5_13 import BAND, COOL, FULL, RIGHT, WRONG, Frame, base, cross, depth, figure, math, page, say, says, side, steps, strips, warm

H = 2.6


@figure("p5-13-wrong-lid", size=(FULL, H), kind="three-views",
        alt="Three small graphs of the light from 540 to 960 per centimetre, for ice of 209 kelvin. A mirror: the curve falls to zero between 590 and 745, a deep hole. Air that takes and sends: the curve runs on without a hole. Measured: the steps follow the same smooth curve, without a hole.")
def draw(c):
    page(c, FULL, H)
    ice = 209
    for k, name in enumerate(("if it were a mirror", "if air takes and sends", "what was measured")):
        x = 1.0 + 4.15 * k
        f = Frame(c, (540, 960), (0, 185), (x, 0.95, x + 3.65, 5.3))
        nus = [540 + 2 * i for i in range(211)]
        whole = [f(nu, warm(nu, ice)) for nu in nus]
        if k == 0:
            c.path(whole, color="muted", width=0.7, dash="dashed")
            c.path([f(nu, warm(nu, ice) * math.exp(-min(60, depth(420, nu - BAND)))) for nu in nus], color=WRONG, width=1.6)
            say(c, *(f(BAND, 25)), "a hole", pos="center", color=WRONG)
            cross(c, x + 3.2, 4.6, 0.22)
        elif k == 1:
            c.path(whole, color=RIGHT, width=1.6)
        else:
            steps(c, f, [r for r in strips("plateau") if r[1] < 990 and r[0] > 540 - 20], COOL)
            c.path(whole, color=RIGHT, width=1.2, layer=3)
        base(c, f, "cm⁻¹", (600, 700, 800, 900), over=0.2)
        side(c, f, "", (0, 50, 100, 150) if k == 0 else (), over=0.2)
        say(c, x + 0.1, 5.75, name)
    say(c, 0.2, 6.25, "light for each cm⁻¹, mW/m², over ice of 209 K", size="footnotesize", color="mutedtext")
    says(c, 13.2, 6.25, "calculated, right: measured")
