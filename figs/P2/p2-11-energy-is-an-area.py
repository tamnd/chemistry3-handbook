"""P2, Chapter 11, fig:ele-energy-is-an-area. The voltage is a height, the charge is a width, the energy is the area."""

from _p2_11 import electron
from _p2_11_gibbs import E_AG, F

from chb.figlib import WIDE, figure, tint
from chb.figlib import chem as ch


@figure("p2-11-energy-is-an-area", size=(WIDE, 2.4), kind="graph",
        alt="Two rectangles of the same height, 0.460 volt. The first is two moles of electrons wide and has the area "
            "88.7 kilojoules. It belongs to copper with two silver ions. The second is four moles of electrons wide "
            "and has twice the area, 177.5 kilojoules. It belongs to the same equation, doubled.")
def energy_is_an_area(c):
    h, unit = 4.6 * E_AG, 1.35
    for x, z, eq in ((0, 2, r"{0} + 2{1}\to {2} + 2{3}"), (4.4, 4, r"2{0} + 4{1}\to 2{2} + 4{3}")):
        c.path([(x, 0), (x + z * unit, 0), (x + z * unit, h), (x, h)], closed=True, width=1.1, fill=tint("muted", 0.8))
        for i in range(1, z):
            c.segment((x + i * unit, 0), (x + i * unit, h), width=0.5, color="muted", dash="dashed")
        for i in range(z):
            electron(c, (x + (i + 0.5) * unit, h + 0.22), 0.14)
        c.text((x + z * unit / 2, h + 0.65), f"{z * F * E_AG / 1000:.1f} kJ")
        c.brace((x + z * unit, -0.12), (x, -0.12), f"{z} mol of electrons", math=False)
        c.label((x + z * unit / 2, -1.5), eq.format(*(ch.tex(s) for s in ("Cu", "Ag+", "Cu^2+", "Ag"))), pos="center",
                size="footnotesize")
    c.segment((-0.25, 0), (-0.25, h), arrow="<->", width=1.0)
    c.text((-0.4, h / 2), "0.460 V", pos="left", gap=0)
