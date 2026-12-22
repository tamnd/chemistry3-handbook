"""P1, Chapter 13, fig:gas-silver-on-a-turning-plate. How Stern measured the speed of silver atoms in 1920, seen from above."""

import math

from _p1_13 import AIR, MARK, MERCURY, PUSH, tint

from chb.figlib import FULL, figure

R0, SLIT = 5.0, 2.5                                     # the places of the plate and of the slit, not to scale
LOW, HIGH = 0.35, 0.40                                  # mm, how far the line moves (Stern 1920, page 54)
WIDE = 0.4                                              # mm, the line of the frame at rest (page 53)
MID = (LOW + HIGH) / 2


def rim(deg, r=R0):
    a = math.radians(deg)
    return (r * math.cos(a), r * math.sin(a))


def frame(c, turn):
    """The frame with its wire in the middle, one slit and one plate."""
    c.path([rim(a) for a in range(-28 + turn, 29 + turn, 2)], color="ink", width=2.4)
    for side in (-1, 1):
        a, b = rim(turn + side * 3, SLIT), rim(turn + side * 34, SLIT)
        c.segment(a, b, width=1.4)
    c.circle((0, 0), 0.22, color=PUSH, fill=tint(PUSH, 0.3))


@figure("p1-13-silver-on-a-turning-plate", size=(FULL, 2.35), panels=3, ratios=(1, 1, 1.75), kind="apparatus",
        alt="Three pictures. First: a hot wire with silver, a slit and a plate, all at rest. The atoms fly straight and "
            "land on the mark in the middle. Second: the frame has turned on while an atom flew straight from the slit "
            "to the plate, so the atom lands behind the mark. Third: the lines on the plate. At rest the line lies at "
            "0. With the frame turning one way or the other way it lies 0.35 to 0.40 millimetre to either side, "
            "paler and wider.")
def silver_on_a_turning_plate(a, b, c):
    frame(a, 0)
    a.arrow((0.35, 0), (R0 - 0.15, 0), color=AIR, width=1.3)
    a.text((0.1, -0.95), "wire", size="footnotesize")
    a.text((SLIT, 2.0), "slit", size="footnotesize")
    a.text((R0 - 0.35, 3.25), "plate", size="footnotesize")
    a.text((2.5, -4.2), "at rest")

    turn = 24
    for q in ([rim(k) for k in range(-28, 29, 2)], [rim(-3, SLIT), rim(-34, SLIT)], [rim(3, SLIT), rim(34, SLIT)]):
        b.path(q, color="muted", width=0.8, dash="dashed")
    frame(b, turn)
    b.arrow((0.35, 0), (R0 - 0.15, 0), color=AIR, width=1.3)
    b.segment(rim(turn, R0 - 0.35), rim(turn, R0 + 0.35), color=MARK, width=1.6)
    b.text(rim(turn, R0 + 0.8), "0", size="footnotesize", color=MARK)
    b.path([rim(k, 6.5) for k in range(32, 53, 2)], color=MERCURY, width=1.0)
    b.arrow(rim(50, 6.5), rim(55, 6.5), color=MERCURY, width=1.0)
    b.text((2.5, -4.2), "turning")
    for p in (a, b):
        p.view(-1.0, 6.7, -4.7, 6.0)

    for x, y, soft, words in ((0, 2.6, 0.15, "at rest"), (MID, 0, 0.6, "one way"), (-MID, -2.6, 0.6, "the other way")):
        for grow, k in (((1.0, soft),) if x == 0 else ((1.9, 0.86), (1.45, 0.74), (1.0, soft))):
            w = 4 * WIDE * grow / 2
            c.polygon([(4 * x - w, y - 0.8), (4 * x + w, y - 0.8), (4 * x + w, y + 0.8), (4 * x - w, y + 0.8)], color=None,
                      fill=tint(MERCURY, k))
        c.text((-3.5, y), words, size="footnotesize", pos="left")
    c.segment((0, -3.7), (0, 3.5), color=MARK, width=0.7, dash="dashed")
    c.segment((-3.2, -4.0), (3.2, -4.0), width=0.9)
    for k in range(-8, 9):
        c.segment((0.4 * k, -4.0), (0.4 * k, -3.72 if k % 5 else -3.5), width=0.7)
    for x in (-0.5, 0, 0.5):
        c.text((4 * x, -4.6), f"{x:g}".replace("-", "−"), size="footnotesize")
    c.text((3.5, -4.6), "mm", size="footnotesize")
    c.view(-9.0, 4.6, -5.0, 5.0)
