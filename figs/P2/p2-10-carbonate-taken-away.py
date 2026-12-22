"""P2, Chapter 10, fig:sto-carbonate-taken. A carbonate ion that leaves the crystal takes two protons and goes as gas."""

from _p2_10 import ACID, CLEAR, KIND, block, carbonate, dioxide, disc

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
LOST = ((3, 1), (3, 2), (3, 5))        # two calcium ions and one carbonate ion
assert ch.conserved({"CaCO3": 1, "H3O+": 2}, {"Ca^2+": 1, "CO2": 1, "H2O": 3})


def giver(c, p):
    disc(c, p, "H3O+")
    c.text((p[0], p[1] + 0.95), "oxonium", color=ACID)


@figure("p2-10-carbonate-taken-away", size=(FULL, 2.9), kind="particles",
        alt="Left a crystal of calcium and carbonate ions in water. Arrows lead one carbonate ion from it through three "
            "states. It takes a proton from an oxonium ion, then a second one, and then it is a carbon dioxide molecule, "
            "which rises into a bubble. Calcium ions stay in the water beside the crystal.")
def taken(c):
    c.path([(0, 0), (26, 0), (26, 8.6), (0, 8.6)], closed=True, color=None, fill=CLEAR, layer=BACK)
    c.segment((0, 8.6), (26, 8.6), color="muted", width=0.8)
    block(c, 0.8, 0.8, 4, 6, skip=LOST)
    for p in ((6.0, 1.2), (7.6, 2.4)):
        disc(c, p, "Ca^2+")
    c.text((8.4, 1.4), "calcium stays in the water", pos="right", gap=0)
    y, r = 4.6, KIND["CO3^2-"][0]
    xs = (6.6, 12.2, 17.8)
    c.arrow((4.6, y - 1.0), (xs[0] - 0.9, y - 0.1), color="ink", width=1.0)
    for x, taken_up in zip(xs, ((), (60,), (60, 120)), strict=True):
        carbonate(c, (x, y), taken_up)
    for x0, x1 in zip(xs[:-1], xs[1:], strict=True):
        c.arrow((x0 + r + 0.35, y), (x1 - r - 0.35, y), color="ink", width=1.0)
        m = (x0 + x1) / 2
        giver(c, (m, y + 1.7))
        c.path([(m + 0.2, y + 1.25), (m + 0.5, y + 0.6), (m + 1.3, y + 0.15)], color=ACID, width=1.0, arrow="->")
    c.label((xs[0], y - 1.15), ch.tex("CO3^2-"), pos="center")
    c.label((xs[1], y - 1.15), ch.tex("HCO3-"), pos="center")
    c.label((xs[2], y - 1.15), ch.tex("H2CO3"), pos="center")
    c.arrow((xs[2] + 1.0, y + 0.2), (22.0, y + 0.9), color="ink", width=1.0)
    c.circle((23.4, 6.3), 1.5, color="muted", width=0.8, fill="white")
    dioxide(c, (23.1, 6.8), turn=20)
    dioxide(c, (23.7, 5.8), turn=-35)
    c.text((23.4, 4.3), "carbon dioxide")
    c.arrow((23.4, 8.0), (23.4, 9.6), color="ink", width=1.0)
    c.text((22.9, 9.4), "away", pos="left", gap=0)
