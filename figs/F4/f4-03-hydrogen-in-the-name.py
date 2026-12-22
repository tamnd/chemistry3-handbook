"""F4, Chapter 3, fig:sal-hydrogen-in-the-name. Carbonate, hydrogencarbonate and carbonic acid."""

from _f4_ions import named
from _f4_tags import PLUS, page

from chb.figlib import FULL, figure, molecules

ROW = (("carbonate", "CO_3", -2, "carbonate"), ("hydrogencarbonate", "HCO_3", -1, "hydrogencarbonate"),
       ("carbonic-acid", "H_2CO_3", 0, "carbonic acid"))


@figure("f4-03-hydrogen-in-the-name", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Three Lewis structures in a row, joined by two arrows with a hydrogen ion on each. The carbonate ion with "
            "two negative charges, the hydrogencarbonate ion with one, and the molecule of carbonic acid with none.")
def hydrogen_in_the_name(c):
    page(c, FULL, 1.8)
    for i, (name, sym, q, words) in enumerate(ROW):
        x = 1.6 + 5.0 * i
        assert molecules.structure(f"structures/{name}.yaml").charge == q == i - 2
        named(c, name, x, 3.2, 1.45, sym, q, words, bond=0.8)
        if i < 2:
            c.arrow((x + 1.95, 3.1), (x + 3.05, 3.1), color=PLUS, width=1.6)
            c.label((x + 2.5, 3.5), r"+\,\mathrm{H^+}", pos="center", color=PLUS)
