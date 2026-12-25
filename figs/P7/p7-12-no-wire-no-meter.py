"""P7, Chapter 12, fig:pou-no-wire-no-meter. A cell with a wire, and a nail."""

from _p7 import COPPER, METAL, STRUT, ZINC, electron, liquid, meter, page, plate, vessel
from _p7_12 import OXIDIZED

from chb.figlib import FULL, MARK, figure


@figure("p7-12-no-wire-no-meter", size=(FULL, 2.5), kind="drawing",
        alt="Left: zinc and copper in a glass, joined by a wire with a meter for amperes, and electrons in the wire. Right: one nail that lies in a glass. Iron ions leave at one place, oxygen "
            "comes to another, and electrons go inside the metal from the first to the second.")
def wire(c):
    page(c, FULL, 2.5)
    liquid(c, 0.7, 0.9, 5.3, 3.4)
    plate(c, 1.3, 1.2, 1.65, 4.6, ZINC)
    plate(c, 4.35, 1.2, 4.7, 4.6, COPPER)
    vessel(c, 0.7, 0.9, 5.3, 4.0)
    c.path([(1.47, 4.6), (1.47, 5.4), (4.53, 5.4), (4.53, 4.6)], width=1.1)
    meter(c, 3.0, 5.4, 0.4, "A")
    for x in (1.95, 2.3, 3.75, 4.1):
        electron(c, x, 5.4, 0.12)
    c.arrow((1.9, 5.75), (2.45, 5.75), width=0.8)
    c.text((1.85, 2.2), STRUT + "zinc", pos="right", gap=1)
    c.text((4.2, 2.2), STRUT + "copper", pos="left", gap=1)
    c.text((3.0, 0.5), STRUT + "every electron passes the meter")
    liquid(c, 6.9, 0.9, 12.9, 4.4)
    y = 2.3
    plate(c, 7.7, y - 0.3, 11.7, y + 0.3, METAL)
    plate(c, 7.45, y - 0.6, 7.7, y + 0.6, METAL)
    c.path([(11.7, y - 0.3), (12.4, y), (11.7, y + 0.3)], closed=True, width=0.7, fill=METAL)
    vessel(c, 6.9, 0.9, 12.9, 5.0)
    c.arrow((8.5, y + 0.38), (8.5, y + 1.2), width=1.0, color=OXIDIZED, layer=MARK)
    c.text((8.6, y + 1.05), r"$\mathrm{Fe^{2+}}$ leaves", pos="right", gap=2)
    c.arrow((11.2, y + 1.2), (11.2, y + 0.38), width=1.0, color="#86198F", layer=MARK)
    c.text((11.2, y + 1.25), r"$\mathrm{O_2}$ comes", pos="above", gap=2)
    for x in (9.0, 9.7, 10.4):
        electron(c, x, y, 0.13)
        c.arrow((x + 0.17, y), (x + 0.5, y), width=0.8, color="white", layer=MARK)
    c.text((9.9, 0.5), STRUT + "no place for a meter")
