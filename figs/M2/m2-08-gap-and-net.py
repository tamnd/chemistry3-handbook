"""M2, Chapter 8, fig:mse-net-gap. The gap against the length of the bond for solids with the net of diamond: two dials, length and difference."""

from _m2_08 import CELL, FULL, FULLC, GAP, MINUS, PLUS, figure, math, page, pl, say

GROUPS = ((("C", "Si", "Ge", "Sn"), FULLC), (("GaP", "GaAs", "InP", "InAs", "InSb"), PLUS), (("ZnS", "CdTe"), MINUS))
SIDE = {"InSb": "right", "Sn": "below", "Ge": "below", "InAs": "above", "InP": "right", "GaAs": "above", "Si": "left", "GaP": "left"}
NAMES = {"C": "diamond", "Sn": "grey tin"}


def bond(s):
    return 281.0 if s == "Sn" else math.sqrt(3) / 4 * CELL[s] * 100


assert [round(bond(s)) for s in ("C", "Si", "Ge", "GaP", "ZnS")] == [154, 235, 245, 236, 235]


@figure("m2-08-gap-and-net", size=(FULL, 3.0), kind="graph",
        alt="The gap in electronvolts against the length of the bond from 140 to 300 picometres for eleven solids. The dark points fall from diamond at 154 and 5.47 over silicon and germanium to "
            "grey tin near zero. The blue points lie above them, and the orange points higher still.")
def gaps(c):
    page(c, FULL, 3.0)
    f = pl.Frame(c, (140, 300), (0, 6), box=(1.5, 1.2, 11.9, 6.9))
    f.axes(x="", y="", xticks=[140, 180, 220, 260, 300], yticks=[0, 1, 2, 3, 4, 5, 6])
    for names, ink in GROUPS:
        pts = [f(bond(s), GAP[s]) for s in names]
        if ink == FULLC:
            c.path(pts, color=ink, width=0.9, dash="dashed")
        for s, p in zip(names, pts, strict=True):
            c.point(p, color=ink, r=3.4)
            say(c, *p, NAMES.get(s, s), pos=SIDE.get(s, "right"), gap=4, color=ink)
    say(c, 0.5, 7.25, "gap in eV", pos="right")
    say(c, 6.7, 0.35, "length of the bond in pm")
