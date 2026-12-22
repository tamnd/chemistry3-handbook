"""F4, Chapter 3, fig:sal-ion-charges. The usual charges of simple ions, in their places in the periodic table."""

from _f4_tags import MINUS, PLUS, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el
from chb.figlib.ptable import cell, square

CHARGE = {**dict.fromkeys(("Li", "Na", "K", "Rb", "Cs", "Ag"), 1),
          **dict.fromkeys(("Mg", "Ca", "Sr", "Ba", "Zn", "Cd"), 2), "Al": 3, "N": -3, "P": -3,
          **dict.fromkeys(("O", "S", "Se"), -2), **dict.fromkeys(("F", "Cl", "Br", "I"), -1)}


@figure("f4-03-ion-charges", size=(FULL, 2.35), kind="periodic-table",
        alt="The first six rows of the periodic table with the usual charges of simple ions. Group 1 forms ions with "
            "one positive charge, magnesium to barium with two, aluminium with three. Nitrogen and phosphorus form "
            "ions with three negative charges, oxygen, sulfur and selenium with two, fluorine to iodine with one. "
            "Silver has one, zinc and cadmium have two positive charges. All other fields are empty.")
def ion_charges(c):
    for s in el.SYMBOLS:
        x, y = cell(s)
        if -y > 6 or y != int(y):
            continue
        q = CHARGE.get(s)
        square(c, x, y, tint(PLUS if q > 0 else MINUS, 0.84) if q else None)
        c.label((x, y), el.formula(s, q) if q else rf"\mathrm{{{s}}}", pos="center", color="ink" if q else "muted",
                size="footnotesize", tick=True, box=(0.4, 0.25))
    for g, top in ((1, -1), (2, -2), (13, -2), (15, -2), (16, -2), (17, -2)):
        c.label((g, top + 0.5), str(g), pos="above", size="footnotesize", color="muted", tick=True, gap=1.5)
    c.text((7.5, -1.3), "blue: positive ions", color=PLUS)
    c.text((7.5, -2.2), "red: negative ions", color=MINUS)
