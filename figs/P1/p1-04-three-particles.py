"""P1, Chapter 4, fig:nuc-three-particles. The proton, the neutron and the electron: charge and mass (codata2022)."""

from _p1_04 import METAL, NEG, POS

from chb.figlib import WIDE, figure, tint

ROWS = (("proton", "+1", 1.007276, POS), ("neutron", "0", 1.008665, tint(METAL, 0.7)), ("electron", "\u22121", 0.000549, NEG))
assert round(ROWS[0][2] / ROWS[2][2], -1) == 1830
UNIT = 3.6


@figure("p1-04-three-particles", size=(WIDE, 1.75), kind="drawing",
        alt="A table with three rows. The proton has the charge plus one and the mass 1.007276 u. The neutron has no charge "
            "and the mass 1.008665 u. The electron has the charge minus one and the mass 0.000549 u. Bars show the masses: "
            "two long bars of nearly the same length, and for the electron a line too thin to have a length.")
def three_particles(c):
    c.text((2.35, 3.42), "charge, in e", pos="center")
    c.text((3.4, 3.42), "mass, in u", pos="right", gap=0)
    for y, (name, charge, mass, col) in zip((2.6, 1.6, 0.6), ROWS, strict=True):
        c.circle((0, y), 0.3 if mass > 1 else 0.11, color="ink", width=0.5, fill=col)
        c.text((0.42, y), name, pos="right", gap=0)
        c.text((2.35, y), charge, pos="center")
        c.polygon([(3.4, y - 0.2), (3.4 + UNIT * mass, y - 0.2), (3.4 + UNIT * mass, y + 0.2), (3.4, y + 0.2)], fill=col,
                  color="ink" if mass > 1 else NEG, width=0.4)
        c.text((3.4 + UNIT * mass, y), f"{mass:.6f}", pos="right", gap=4)
    c.view(-0.4, 8.6, 0.1, 3.7)
