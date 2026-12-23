"""P4, Chapter 12, fig:cro-pull-push. The energy of two single charges in water at 25 °C against their distance."""

from _p4_12 import FORWARD, FULL, MINUS, PLUS, RC, RT, UNDER, frame, ion, page, tint

from chb.figlib import figure


def energy(r, z):
    """kJ/mol at r nm."""
    return z * RT / 1000 * RC / r


@figure("p4-12-pull-and-push", size=(FULL, 2.7), kind="graph",
        alt="Two curves of the energy against the distance. The upper one, for equal signs, falls from 6 to nearly zero. The lower one, for opposite signs, is "
            "its mirror image. A shaded band shows plus and minus RT. Both curves enter the band at 0.72 nanometres.")
def pull(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 3), (-8, 8), (1.7, 0.95, 12.6, 6.2))
    rt = RT / 1000
    c.polygon([f(0, -rt), f(3, -rt), f(3, rt), f(0, rt)], color=None, fill=tint(FORWARD, 0.86), layer=UNDER)
    f.axes("r", "E", "nm", "kJ/mol", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(-8, -4, 0, 4, 8))
    f.curve(lambda r: energy(r, 1), 0.27, 3, color=PLUS, width=2.0)
    f.curve(lambda r: energy(r, -1), 0.27, 3, color=MINUS, width=2.0)
    assert abs(energy(0.5, 1) - 3.5) < 0.06 and abs(energy(RC, 1) - rt) < 1e-9
    for z in (1, -1):
        f.point(RC, z * rt, r=2.4)
        c.segment(f(RC, z * rt), f(RC, 0), color="muted", width=0.9, dash="dashed")
    c.label(tuple(f(RC, 0) + (0.12, 0)), r"0.72\ \mathrm{nm}", pos="right", gap=0)
    c.label(tuple(f(2.95, 1.6)), r"\pm RT", pos="left", gap=0, color=FORWARD)
    x, y = f(1.05, 5.4)
    ion(c, x, y, "+", 0.24)
    ion(c, x + 0.7, y, "+", 0.24)
    c.text((x + 1.15, y), "equal signs: a hill", pos="right", gap=0, color=PLUS)
    x, y = f(1.05, -5.4)
    ion(c, x, y, "+", 0.24)
    ion(c, x + 0.7, y, "-", 0.24)
    c.text((x + 1.15, y), "opposite signs: a slope towards each other", pos="right", gap=0, color=MINUS)
