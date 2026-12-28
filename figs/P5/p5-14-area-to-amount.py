"""P5, Chapter 14, fig:unk-area. Five known amounts, the line through them, and the unknown one."""

from _p5 import invented
from _p5_14 import BLUE, FULL, RED, Frame, base, figure, page, say, says, side

H = 2.9
KNOWN = ((2, 0.101), (4, 0.198), (6, 0.305), (8, 0.397), (10, 0.503))
MX, MY = sum(x for x, _ in KNOWN) / 5, sum(y for _, y in KNOWN) / 5
SLOPE = sum((x - MX) * (y - MY) for x, y in KNOWN) / sum((x - MX) ** 2 for x, _ in KNOWN)
CUT = MY - SLOPE * MX
AREA = 0.264
AMOUNT = (AREA - CUT) / SLOPE
assert round(SLOPE, 4) == 0.0501 or round(SLOPE, 4) == 0.0502, SLOPE
assert round(AMOUNT, 2) == 5.27 and abs(CUT) < 0.001


@figure("p5-14-area-to-amount", size=(FULL, H), kind="graph",
        alt="The area of a line against the amount of the gas. Five open rings at 2, 4, 6, 8 and 10 units lie on a straight line through zero. A dashed way goes from the area 0.264 on the left to the line and down to 5.3 units.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 11), (0, 0.55), (1.5, 1.2, 10.4, 6.2))
    c.segment(f(0, CUT), f(10.6, CUT + 10.6 * SLOPE), color=BLUE, width=1.5)
    c.path([f(0, AREA), f(AMOUNT, AREA)], color=RED, width=1.3, dash="dashed")
    c.arrow(f(AMOUNT, AREA), f(AMOUNT, 0), color=RED, width=1.3, dash="dashed")
    invented(c, [f(*p) for p in KNOWN], r=0.1)
    say(c, *(f(0.2, AREA) + (0, 0.27)), "the unknown: 0.264", color=RED)
    say(c, *(f(AMOUNT, 0.1) + (0.12, 0)), "5.3 units", color=RED)
    say(c, *(f(8.2, 0.38) + (0.1, 0)), "five known amounts", color=BLUE)
    base(c, f, "amount of the gas, units", range(0, 11, 2))
    side(c, f, "", (0, 0.1, 0.2, 0.3, 0.4, 0.5))
    say(c, 0.1, 6.9, "area of the line")
    says(c, 0.1, 0.3, "invented", pos="right")
