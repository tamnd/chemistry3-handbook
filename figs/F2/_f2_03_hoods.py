"""Shared by the two figures of the paper lab of F2, Chapter 3: a hood, a person, a beaker with a vapour, and a letter."""

from _f2_03 import HOOD_H, STEEL, beaker, hood, person, place, vapour

from chb.figlib import tint

UP = [(0, 0.05), (0.14, 0.2), (0.32, 0.12), (0.3, 0.38), (0.55, 0.45), (0.5, 0.75), (0.75, 0.9)]             # a vapour that goes to the back
OUT = [(0.05, 0.05), (-0.15, 0.2), (0.12, 0.3), (-0.4, 0.4), (-0.2, 0.62), (-0.62, 0.72), (-0.45, 1.0), (-0.75, 1.2)]    # one that comes to the face


def scene(c, at, s, letter, *, sash=1.7, work=1.5, out=False, reach=(1.72, -1.02), lean=0.0, who=True, liquid=True):
    """A hood with its floor at `at`. `work` is where the beaker stands, `out` says that its vapour comes out."""
    hood(c, at, s, sash=sash, duct=0.35)
    if who:
        person(c, (at[0] + (-1.25 if not lean else -0.3) * s, at[1] + (1.95 if not lean else 1.7) * s), s, reach=reach, lean=lean)
    if liquid:
        x = at[0] + work * s
        beaker(c, x, at[1], 0.55 * s, 0.62 * s)
        vapour(c, (x, at[1] + 0.68 * s), [(u * s, v * s) for u, v in (OUT if out else UP)], r=0.05)
    c.text((at[0] - 2.35 * s, at[1] + (HOOD_H + 0.1) * s), letter, pos="right", gap=0)


def box(c, at, s, x0, x1, y0, y1, fill=0.6):
    c.polygon(place([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], at, s), fill=tint(STEEL, fill), width=0.9)
