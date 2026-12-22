"""F4, Chapter 3, fig:sal-ate-ite. Sulfate and sulfite, nitrate and nitrite."""

from _f4_ions import named
from _f4_tags import MARK, page

from chb.figlib import FULL, figure


@figure("f4-03-ate-and-ite", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Lewis structures of four ions in two pairs. Sulfate has four oxygens and sulfite three, both with two "
            "negative charges. Nitrate has three oxygens and nitrite two, both with one negative charge. An arrow in "
            "each pair says: one oxygen less.")
def ate_and_ite(c):
    page(c, FULL, 2.0)
    for x, one, two in ((1.4, ("sulfate", "SO_4", -2), ("sulfite", "SO_3", -2)),
                        (8.3, ("nitrate", "NO_3", -1), ("nitrite", "NO_2", -1))):
        for u, (name, sym, q) in ((x, one), (x + 3.7, two)):
            named(c, name, u, 3.45, 1.45, sym, q, name, bond=0.8)
        c.arrow((x + 1.45, 3.45), (x + 2.3, 3.45), color=MARK, width=1.6)
        c.text((x + 1.87, 4.0), "− O", color=MARK)
