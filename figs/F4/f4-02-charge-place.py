"""F4, Chapter 2, fig:sym-charge-place. The sulfate ion: five atoms and one charge for all of them."""

from _f4_ions import ion
from _f4_signs import COUNT, MINUS, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import molecules

SULFATE = molecules.structure("structures/sulfate.yaml")
assert SULFATE.charge == -2 and len(SULFATE.atoms) == 5


@figure("f4-02-charge-place", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="On the left the sulfate ion as a drawing, a sulfur with four oxygens round it, inside a frame. On the right its formula, "
            "SO4 with 2 minus above. The 4 belongs to the oxygen alone. The 2 minus belongs to the whole group.")
def charge_place(c):
    page(c, FULL, 1.75)
    c.rounded_rect(0.4, 0.15, 5.0, 4.3, 0.15, fill=tint(MINUS, 0.94), color=MINUS, width=1.0)
    ion(c, "sulfate", 2.7, 2.22, bond=0.95)
    c.label((8.7, 2.3), r"\fontsize{34}{34}\selectfont $\mathrm{SO}$", pos="center", math=False, box=(1.9, 0.9))
    c.label((10.0, 1.9), "4", pos="center", color=COUNT, size="LARGE")
    c.label((10.0, 2.8), "2{-}", pos="center", color=MINUS, size="LARGE")
    c.segment((10.35, 1.75), (10.9, 1.3), color=COUNT, width=0.8)
    c.text((10.95, 1.3), STRUT + "only the", pos="right", gap=1, color=COUNT)
    c.text((10.95, 0.85), STRUT + "oxygens", pos="right", gap=1, color=COUNT)
    c.segment((10.4, 2.95), (10.9, 3.35), color=MINUS, width=0.8)
    c.text((10.95, 3.75), STRUT + "all five", pos="right", gap=1, color=MINUS)
    c.text((10.95, 3.3), STRUT + "atoms", pos="right", gap=1, color=MINUS)
