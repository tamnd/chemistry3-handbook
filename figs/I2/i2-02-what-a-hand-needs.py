"""I2, Chapter 2, fig:lig-blue. The blue solution: the glass, the particles, the formula. The shape of the ion is drawn after the usual numbers,
four close neighbours and two further away; the colour is drawn after words."""

import math

from _i2_02 import f, page, panel, space, tint

from chb.figlib import FULL, figure

COLOURS = "real"
BLUE, COPPER, OXYGEN, HYDROGEN = "#2F80D0", "#B45309", "#C2410C", "#64748B"


def water(o, out, roll):
    """The oxygen at o in pm and its two hydrogen atoms: out is the direction away from the metal, roll turns the molecule round it."""
    s = math.hypot(*out)
    u = [x / s for x in out]
    v = [0, 0, 1] if abs(u[2]) < 0.9 else [0, 1, 0]
    g = sum(a * b for a, b in zip(u, v, strict=True))
    v = [b - g * a for a, b in zip(u, v, strict=True)]
    s = math.hypot(*v)
    v = [x / s for x in v]
    w = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    side = [math.cos(roll) * a + math.sin(roll) * b for a, b in zip(v, w, strict=True)]
    h = math.radians(52.2)
    return [tuple(o), *(tuple(p + 95.8 * (math.cos(h) * a + s * math.sin(h) * b) for p, a, b in zip(o, u, side, strict=True)) for s in (1, -1))]


@figure("i2-02-what-a-hand-needs", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three views. Left a glass with a blue solution. In the middle a copper ion with six water molecules in space: each one turns its "
            "oxygen to the copper and its two hydrogen atoms away; four are close, one stands further away in front and one behind. Two free "
            "water molecules at the edge lie in any direction. Right the formula, copper with six water and the charge 2 plus.")
def what_a_hand_needs(c):
    page(c, FULL, 2.75)
    for x0, x1, title in ((0.1, 3.3, "the glass"), (3.5, 9.9, "the particles"), (10.1, 13.35, "the formula")):
        panel(c, x0, 0.15, x1, 6.8, title)
    c.polygon([(0.85, 1.2), (2.55, 1.2), (2.65, 4.3), (0.75, 4.3)], fill=tint(BLUE, 0.3), color=None)
    c.path([(0.68, 5.5), (0.8, 1.15), (2.6, 1.15), (2.72, 5.5)], width=1.6)
    c.path([(0.72, 4.3), (2.68, 4.3)], color=BLUE, width=1.2)
    c.text((1.7, 0.65), r"\strut a blue solution", gap=0)
    atoms, sticks = [((0, 0, 0), "Cu", COPPER, 0.4)], []
    for k, (p, roll) in enumerate((((196, 0, 0), 0.3), ((-196, 0, 0), 0.2), ((0, 196, 0), 1.2), ((0, -196, 0), 0.4), ((0, 0, 240), 0.9), ((0, 0, -240), 0.1))):
        o, a, b = water(p, p, roll)
        n = len(atoms)
        atoms += [(o, "O", OXYGEN, 0.3), (a, "", HYDROGEN, 0.17), (b, "", HYDROGEN, 0.17)]
        sticks += [(0, n, "#94A3B8" if k > 3 else "ink"), (n, n + 1, "ink"), (n, n + 2, "ink")]
    space(c, (6.7, 3.55), atoms, sticks, 32, 24, 0.0088)
    for (x, y), a in (((4.3, 5.5), 70), ((9.05, 1.35), 200)):
        o = water((0, 0, 0), (math.cos(math.radians(a)), math.sin(math.radians(a)), 0), 1.57)
        space(c, (x, y), [(o[0], "O", OXYGEN, 0.27), (o[1], "", HYDROGEN, 0.16), (o[2], "", HYDROGEN, 0.16)], [(0, 1, "ink"), (0, 2, "ink")], 0, 0, 0.0082)
    c.text((11.72, 4.0), f("[Cu(H2O)6]", "2+"), size="large", gap=0)
    c.text((11.72, 2.9), r"\strut four water close,", gap=0, size="footnotesize")
    c.text((11.72, 2.45), r"\strut two further away", gap=0, size="footnotesize")
