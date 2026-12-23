"""A1, Chapter 3, fig:std-by-mass. The base from a burette, and the base from a bottle that is weighed before and after."""

import math

from _a1_03 import RIM, STRUT, balance, drop, flask, page, tube

from chb.figlib import FULL, figure

PINK, BASE = "#F9DCE6", "#F3D9B8"


@figure("a1-03-by-volume-by-mass", size=(FULL, 2.3), aspect="auto", kind="apparatus",
        alt="Left, a burette above a flask, with the words read 24.87 mL, doubt 0.116 percent. Right, a small bottle with a bent tip above a flask, and the same bottle on a balance that "
            "shows 24.92 g less, doubt under 0.01 percent.")
def both(c):
    page(c, FULL, 2.3)
    c.segment((6.05, 0.3), (6.05, 5.6), color="light", width=1.2)
    flask(c, 1.4, 0.35, 1.7, fill=PINK, level=0.45)
    tube(c, 1.4, 2.2, 3.4, 0.4, full=0.45, fill=BASE)
    drop(c, 1.4, 1.75, 0.07)
    c.text((2.6, 4.6), STRUT + "by volume", pos="right")
    c.text((2.6, 3.6), STRUT + "24.87 mL", pos="right", color="#B45309")
    c.text((2.6, 3.1), STRUT + "in doubt: 0.116 \\%", pos="right", color="mutedtext")
    flask(c, 7.55, 0.35, 1.7, fill=PINK, level=0.45)

    def squeeze(x, y, turn):
        a = math.radians(turn)
        at = lambda p, q: (x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a))
        c.polygon([at(p, q) for p, q in ((-0.45, 0), (0.45, 0), (0.45, 1.15), (0.14, 1.4), (-0.14, 1.4), (-0.45, 1.15))], fill="white", color=RIM, width=1.0)
        c.polygon([at(p, q) for p, q in ((-0.4, 0.05), (0.4, 0.05), (0.4, 0.75), (-0.4, 0.75))] if not turn else
                  [at(p, q) for p, q in ((-0.4, 0.5), (0.4, 0.2), (0.4, 1.12), (0.12, 1.35), (-0.12, 1.35), (-0.4, 1.12))], fill=BASE, color=None)
        c.polygon([at(p, q) for p, q in ((-0.16, 1.4), (0.16, 1.4), (0.045, 2.05), (-0.045, 2.05))], fill="#E5E7EB", color="#4B5563", width=0.9)
        return at(0, 2.05)

    tip = squeeze(8.75, 4.55, 135)
    drop(c, tip[0] - 0.03, tip[1] - 0.32, 0.07)
    z = balance(c, 11.75, 0.35, 2.7, "$-$24.92 g")
    squeeze(11.75, z, 0)
    c.text((10.0, 5.2), STRUT + "by mass", pos="right")
    c.text((10.0, 4.7), STRUT + "in doubt: under 0.01 \\%", pos="right", color="mutedtext")
