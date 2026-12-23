"""P3, Chapter 2, fig:acc-boil. One mole of water boils away at 1.013 bar (nistfluid2026)."""

from _p3 import GREY, HEAT, STRUT, WORK, page, tint
from _p3_02 import R, WATER, bars

from chb.figlib import FULL, figure

W, H = FULL, 2.45
Q, WORK_KJ = 40.65, -R * 373.1 / 1000
assert round(WORK_KJ, 2) == -3.10 and round(Q + WORK_KJ, 2) == 37.55


@figure("p3-02-boil-account", size=(W, H), kind="drawing",
        alt="Left: a tiny square for 18 millilitres of liquid water next to a large square for 30 litres of steam. Right: three bars. Heat plus 40.65 kilojoules, work minus 3.10 kilojoules, and the change of the internal energy, plus 37.55 "
            "kilojoules.")
def boil(c):
    page(c, W, H)
    side = 3.7
    c.polygon([(2.4, 1.0), (2.4 + side, 1.0), (2.4 + side, 1.0 + side), (2.4, 1.0 + side)], fill=tint(WATER, 0.85), color=WATER, width=1.0)
    s = side / 40                                           # the areas have the ratio of the two volumes, 1 to 1600
    c.polygon([(1.2, 1.0), (1.2 + s, 1.0), (1.2 + s, 1.0 + s), (1.2, 1.0 + s)], fill=WATER, color=WATER, width=0.8)
    c.text((1.2, 0.55), STRUT + "liquid")
    c.text((1.2, 1.5), STRUT + "0.019 L", color=WATER)
    c.text((4.25, 2.85), STRUT + "30 L of steam", color=WATER)
    for k in range(4):
        c.arrow((2.95 + 0.87 * k, 4.8), (2.95 + 0.87 * k, 5.6), color=GREY, width=1.0)
    c.text((4.25, 5.85), STRUT + "the air must go", color="mutedtext")
    bars(c, 7.6, 1.9, 1.1, (Q, WORK_KJ, Q + WORK_KJ), (HEAT, WORK, GREY), 3.0 / Q, ("$q = 40.65$ kJ", "$w = -3.10$ kJ", r"$\Delta U = 37.55$ kJ"))
