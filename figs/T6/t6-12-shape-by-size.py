"""T6, Chapter 12, section 1. A ball, a flat one, a cap."""

# names
import math

from _t6 import GREY, TANK, page, panel, says, words
from _t6_12 import SKIN, bubble, flat, liquid

from chb.figlib import FULL, figure
# end

H = 2.5


@figure("t6-12-shape-by-size", size=(FULL, H), kind="drawing",
        alt="Three rising bubbles. The small one is a ball. The middle one is flat and wobbles on its way. The large one is a cap, round above and nearly flat below.")
def way(c):
    page(c, FULL, H)
    names = (("small", "a ball", "the skin wins"), ("larger", "flat, it wobbles", "a draw"), ("largest", "a cap", "the water wins"))
    for i, (a, b, d) in enumerate(names):
        x0 = 0.15 + 4.5 * i
        panel(c, x0, 0.65, x0 + 4.2, 6.2, a)
        liquid(c, x0 + 0.3, 1.9, x0 + 3.9, 5.5)
        words(c, x0 + 2.1, 1.25, [b, d])
    bubble(c, 2.25, 3.3, 0.22, width=1.6)
    c.arrow((2.25, 3.75), (2.25, 4.7), color=TANK, width=1.4)
    flat(c, 6.75, 3.0, 0.75, 0.42, width=1.6)
    c.path([(6.75, 3.6), (6.45, 3.95), (7.05, 4.3), (6.6, 4.65), (6.9, 5.0)], color=TANK, width=1.4, arrow="->")
    cap = [(11.25 + 1.25 * math.cos(math.radians(t)), 2.35 + 1.25 * math.sin(math.radians(t))) for t in range(20, 161, 4)]
    c.path([*cap, (10.7, 2.68), (11.25, 2.62), (11.8, 2.68)], closed=True, color=SKIN, width=1.6, fill="#ffffff")
    c.arrow((11.25, 3.9), (11.25, 4.9), color=TANK, width=1.4)
    for s in (-1, 1):
        c.path([(11.25 + s * 0.35, 2.45), (11.25 + s * 0.8, 2.25), (11.25 + s * 0.75, 2.02)], color=GREY, width=0.9, arrow="->")
    says(c, 13.35, 0.25, "drawn, not to scale")
