"""F4, Chapter 2, fig:sym-two-orders. Baking soda written in two orders, one for thinking and one for finding."""

from _f4_signs import MARK, MINUS, PLUS, STRUT, page, tag

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert ch.atoms_of("NaHCO3") == ch.atoms_of("CHNaO3")


@figure("f4-02-order-in-salts", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="Baking soda in two orders. NaHCO3 has the sodium ion first and then the hydrogencarbonate ion: you see the ions. CHNaO3 has C, "
            "then H, then Na and O by the alphabet: you find it in a list.")
def order_in_salts(c):
    page(c, FULL, 1.5)
    x = tag(c, 1.75, 1.7, r"\mathrm{Na}", 1.1, PLUS, math=True, h=0.8, note="positive ion")
    tag(c, x + 0.45, 1.7, r"\mathrm{HCO_3}", 1.7, MINUS, math=True, h=0.8, note="negative ion")
    for k, t in enumerate((r"\mathrm{C}", r"\mathrm{H}", r"\mathrm{Na}", r"\mathrm{O_3}")):
        tag(c, 7.65 + 1.2 * k, 1.7, t, 1.1, MARK, math=True, h=0.8, note=("first", "second", "", "")[k])
    c.text((11.2, 1.44), STRUT + "N before O", color=MARK)
    c.text((3.4, 3.1), STRUT + "ions first")
    c.text((10.05, 3.1), STRUT + "order of Hill")
    c.text((3.4, 0.5), STRUT + "to see what it is made of", color="mutedtext")
    c.text((10.05, 0.5), STRUT + "to find it in a list", color="mutedtext")
