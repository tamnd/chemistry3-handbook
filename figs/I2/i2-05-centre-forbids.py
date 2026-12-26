"""I2, Chapter 5, fig:hue-centre. The signs of a d cloud and of a p cloud across the centre, and light that cannot join two d clouds."""

import math

from _i2_05 import GREY, cross, hook, page, panel, tint
from chb.figlib import FULL, figure

COLOURS = "real"
PLUS, MINUS = "#B45309", "#1D4ED8"


def leaf(c, o, size, lobes, turn=0.0):
    """Lobes of the form cos(n f): 2 for a clover leaf, 1 for a p cloud. The sign is in the colour and in a letter."""
    for k in range(2 * lobes):
        mid = math.radians(turn) + math.pi * k / lobes
        pts = [o]
        for j in range(-20, 21):
            f = math.pi / (2 * lobes) * j / 20
            r = size * math.cos(lobes * f)
            pts.append((o[0] + r * math.cos(mid + f), o[1] + r * math.sin(mid + f)))
        hue = PLUS if k % 2 == 0 else MINUS
        c.polygon(pts, fill=tint(hue, 0.6), color=hue, width=1.0)
        at = (o[0] + 0.62 * size * math.cos(mid), o[1] + 0.62 * size * math.sin(mid))
        c.segment((at[0] - 0.12, at[1]), (at[0] + 0.12, at[1]), width=1.6)
        if k % 2 == 0:
            c.segment((at[0], at[1] - 0.12), (at[0], at[1] + 0.12), width=1.6)


@figure("i2-05-centre-forbids", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="Three boxes. First: a clover leaf, a d cloud; the lobes across from each other have the same sign, plus and plus, minus and minus. Second: a p cloud; its two lobes have different "
            "signs. Third: from d to d the light does nearly nothing, with a cross; from d to p or from p to d it does, with a hook.")
def centre_forbids(c):
    page(c, FULL, 2.35)
    panel(c, 0.1, 0.1, 4.4, 5.85, "a d cloud")
    leaf(c, (2.25, 3.25), 1.75, 2)
    c.text((2.25, 0.95), r"\strut across the centre:", gap=0, color="muted")
    c.text((2.25, 0.48), r"\strut the same sign", gap=0)
    panel(c, 4.55, 0.1, 8.85, 5.85, "a p cloud")
    leaf(c, (6.7, 3.25), 1.75, 1)
    c.text((6.7, 0.95), r"\strut across the centre:", gap=0, color="muted")
    c.text((6.7, 0.48), r"\strut the other sign", gap=0)
    panel(c, 9.0, 0.1, 13.3, 5.85, "light joins")
    for y, a, b, good in ((4.2, 2, 2, False), (2.2, 2, 1, True)):
        leaf(c, (10.0, y), 0.75, a)
        leaf(c, (12.3, y), 0.75, b)
        c.arrow((10.85, y), (11.45, y), color=GREY, width=1.2)
        (hook if good else cross)(c, 11.15, y + 0.45, 0.16)
        c.text((11.15, y - 1.05), r"\strut " + ("same to other: yes" if good else "same to same: no"), gap=0)
    c.text((11.15, 0.48), r"\strut when there is a centre", gap=0, color="muted")
