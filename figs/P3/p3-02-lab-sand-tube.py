"""P3, Chapter 2, fig:acc-lab-tube. The tube with 50 g of sand: turning, and reading at a slant."""

import math

from _p3 import GREY, STRUT, page, tint
from _p3_02 import BRASS, HOT, SAND

from chb.figlib import FULL, figure

W, H = FULL, 3.1
CLOTH, CARD = "#7DA7C7", "#C9A67A"
S = 0.115                                   # cm on the page for one cm of the tube


@figure("p3-02-lab-sand-tube", size=(W, H), kind="drawing",
        alt="Left: a tube of cardboard, 50 centimetres long and 4 wide, stands upright with sand at the lower end. Folded cloth lies around it 10 centimetres from both ends, where the hands hold it. An arrow turns it upside down, and the "
            "sand falls. Right: the tube lies at a slant with the sand at its low end. The probe of a thermometer goes into the sand from above, through a hole 1.5 centimetres from the end.")
def tube(c):
    page(c, W, H)
    L, w = 50 * S, 4 * S * 1.6              # the width is drawn 1.6 times too large

    def draw(foot, angle, fill, hole=False, falling=False):
        ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))

        def at(a, b):                       # a along the tube from its foot, b across
            return foot[0] + a * ca - b * sa, foot[1] + a * sa + b * ca

        def block(a0, a1, b0, b1, colour, edge, k=0.0, width=0.8):
            c.polygon([at(a0, b0), at(a1, b0), at(a1, b1), at(a0, b1)], fill=tint(colour, k) if k else colour, color=edge, width=width)

        block(0, L, -w / 2, w / 2, CARD, None, 0.75)
        if fill:
            block(0.03, fill, -w / 2, w / 2, SAND, None, 0.15)
        if falling:
            for j in range(46):
                c.circle(at(0.7 + (L - 1.2) * ((j * 0.7549) % 1), w * 0.8 * (((j * 0.5698) % 1) - 0.5)), 0.035, color=None, fill=SAND, n=8)
        c.path([at(0, -w / 2), at(L, -w / 2), at(L, w / 2), at(0, w / 2)], color=BRASS, width=1.4, closed=True)
        for a in (0, L):
            c.segment(at(a, -w / 2 - 0.06), at(a, w / 2 + 0.06), color="ink", width=2.6)
        for a in (10 * S, L - 10 * S):
            for b in (-1, 1):
                block(a - 0.32, a + 0.32, b * (w / 2 + 0.02), b * (w / 2 + 0.17), CLOTH, None, 0.2)
        return at

    sand = 2.5 * S * 1.6
    draw((1.9, 0.75), 90, sand)
    draw((5.6, 0.75), 90, 0.18, falling=True)
    c.path([(2.55, 5.4), (3.15, 5.95), (4.2, 5.95), (4.75, 5.55)], color=GREY, width=1.4, smooth=True)
    c.arrow((4.72, 5.58), (4.95, 5.3), color=GREY, width=1.4)
    c.text((3.75, 6.35), STRUT + "turn", color="mutedtext")
    c.text((3.75, 5.0), STRUT + "cloth, 10 cm")
    c.text((3.75, 4.55), STRUT + "from the end")
    c.arrow((2.85, 4.8), (2.4, 5.2), color="muted", width=0.7)
    c.arrow((0.95, 0.75), (0.95, 0.75 + L), color=GREY, width=0.9, both=True)
    c.text((0.85, 3.6), STRUT + "50 cm", pos="left", gap=0, color="mutedtext")
    c.text((2.45, 1.05), STRUT + "50 g of sand", pos="right", gap=0, color=BRASS)
    c.text((1.9, 0.3), STRUT + "before")
    c.text((5.6, 0.3), STRUT + "one fall later")
    at = draw((8.0, 1.35), 24, 0.62)
    hole = at(1.5 * S * 1.6, w / 2)
    inside, out = at(1.5 * S * 1.6 + 0.1, -w / 2 + 0.12), at(1.5 * S * 1.6 - 0.42, w / 2 + 1.75)
    c.segment(out, inside, color="ink", width=3.0)
    c.segment(out, inside, color="white", width=1.6)
    c.circle(hole, 0.07, color="ink", width=1.0, n=16)
    c.rounded_rect(out[0] - 0.75, out[1], out[0] + 0.75, out[1] + 0.6, 0.1, color="ink", width=1.0, fill="white")
    c.text((out[0], out[1] + 0.3), STRUT + "20.0 °C", color=HOT)
    c.segment((7.4, 0.95), (13.1, 0.95), color="muted", width=0.9)
    c.text((8.7, 5.45), STRUT + "read: the hole is on the upper", pos="right", gap=0)
    c.text((8.7, 5.0), STRUT + "side, 1.5 cm from the end", pos="right", gap=0)
    c.path([(8.95, 4.75), (hole[0] + 0.12, hole[1] + 0.12)], color="muted", width=0.7)
    c.text((10.2, 0.45), STRUT + "the sand is at the low end")
