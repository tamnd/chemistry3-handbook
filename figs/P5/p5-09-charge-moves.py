"""P5, Chapter 9, fig:cfl-charge-moves. Permanganate before and after the jump."""

import math

from _p5 import atom
from _p5_09 import FULL, GREY, JUMP, W, figure, page, photon, say, says, tint, visible

H = 2.5


@figure("p5-09-charge-moves", size=(FULL, H), kind="structure",
        alt="The ion permanganate twice: a manganese atom with four oxygen atoms around it. Left, before the jump, large violet clouds lie on the oxygen atoms and none on the metal. A green photon comes in. Right, after the jump, the clouds on the oxygen atoms are smaller and a cloud lies on the metal. Small arrows point from each oxygen to the metal.")
def draw(c):
    page(c, FULL, H)
    spots = ((-1.25, 0.75), (1.25, 0.75), (-0.75, -1.05), (0.95, -0.95))
    for k, x in enumerate((2.6, 10.4)):
        y = 3.3
        if k:
            c.circle((x, y), 0.72, color=JUMP, width=0.9, fill=tint(JUMP, 0.7), layer=1)
        for a, b in spots:
            p = (x + a, y + b)
            c.circle(p, 0.62 if k == 0 else 0.5, color=JUMP, width=0.9, fill=tint(JUMP, 0.7), layer=1)
            c.segment((x, y), p, color=GREY, width=2.4)
            atom(c, *p, "O", 0.26)
            if k:
                d = math.hypot(a, b)
                q = (-b / d * 0.17, a / d * 0.17)
                c.arrow((x + a * 0.76 + q[0], y + b * 0.76 + q[1]), (x + a * 0.36 + q[0], y + b * 0.36 + q[1]), color=JUMP, width=1.3)
        atom(c, x, y, "Mn", 0.33)
        say(c, x, 5.75, ("before the jump", "after the jump")[k], pos="center")
        say(c, x, 1.2, ("no d electron at the metal", "one electron has gone over to the metal")[k], pos="center", color="mutedtext")
    photon(c, (5.05, 4.7), (4.12, 4.2), visible(526), waves=3, width=1.4)
    say(c, 5.15, 4.75, "green photon, 526 nm")
    c.arrow((5.6, 3.1), (7.6, 3.1), width=1.6)
    say(c, 6.6, 2.65, "charge moves", pos="center", color=JUMP)
    says(c, W - 0.3, 0.4, "drawn, a model")
