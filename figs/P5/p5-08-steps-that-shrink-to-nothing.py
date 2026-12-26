"""P5, Chapter 8, fig:fcp-steps. The ladder of the upper valley of iodine up to its end."""

from _p5_08 import BACK, FULL, GREY, JUMP, Frame, W, axes, figure, num, page, say, says, tint
from _p5_iodine import END, FLOOR, GROUND, upper

H = 3.5
DEPTH = END + GROUND - FLOOR


@figure("p5-08-steps-that-shrink-to-nothing", size=(FULL, H), kind="graph",
        alt="A tall ladder with the energy above the floor upwards. The rungs are 124 per centimetre apart at the bottom, 94 near number 18, 31 near number 50, and they crowd together below the end at 4,382. The rungs from 18 to 50 are violet, because these are the bands that we see. Above the end there are no rungs, and the two atoms are free.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 1), (0, 5000), (1.5, 0.75, 9.0, 8.3))
    axes(c, f, (), (0, 1000, 2000, 3000, 4000), y="energy above the floor in cm⁻¹", yn=num)
    a, b = 2.3, 6.3
    up = lambda e: float(f(0, e)[1])
    c.polygon([(a, up(DEPTH)), (b, up(DEPTH)), (b, up(5000)), (a, up(5000))], color=None, width=0, fill=tint(GREY, 0.8), layer=BACK)
    c.polygon([(a, up(upper(60))), (b, up(upper(60))), (b, up(DEPTH)), (a, up(DEPTH))], color=None, width=0, fill=tint(GREY, 0.45), layer=BACK)
    for v in range(61):
        band = 18 <= v <= 50
        c.segment((a, up(upper(v))), (b, up(upper(v))), color=JUMP if band else GREY, width=0.9 if band else 0.7)
    c.segment((a - 0.3, up(DEPTH)), (b + 0.3, up(DEPTH)), width=1.4)
    say(c, (a + b) / 2, up(4700), "two free atoms", pos="center")
    for v, low in ((1, "from 0 to 1"), (19, "from 18 to 19"), (50, "from 49 to 50")):
        step = upper(v) - upper(v - 1)
        y = (up(upper(v)) + up(upper(v - 1))) / 2
        c.segment((b + 0.08, y), (b + 1.45, y), color=GREY, width=0.7)
        say(c, b + 1.55, y, f"{low}: {round(step)} cm⁻¹")
    say(c, b + 1.55, up(DEPTH) + 0.05, "the end, 4,382 cm⁻¹")
    x = b + 0.3
    c.path([(x, up(upper(18)) + 0.12), (x + 0.2, up(upper(18)) + 0.12), (x + 0.2, up(upper(50)) - 0.12), (x, up(upper(50)) - 0.12)], color=JUMP, width=1.0)
    say(c, b + 1.55, up(3050) + 0.21, "18 to 50: these we see", color=JUMP)
    say(c, b + 1.55, up(3050) - 0.21, "as bands", color=JUMP)
    c.segment((x + 0.2, up(3050)), (b + 1.45, up(3050)), color=JUMP, width=0.7)
    says(c, W - 0.2, 0.3, "computed from the constants of the tables")
