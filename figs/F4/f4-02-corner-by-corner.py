"""F4, Chapter 2, fig:sym-corner-by-corner. The symbol O alone, and then with one place filled at a time."""

from _f4_signs import COUNT, MARK, MINUS, PLUS, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import elements as el

CARDS = ((r"\mathrm{O}", "ink", "an atom", "of oxygen", 1, 1, 0), (r"\mathrm{^{18}O}", PLUS, "a heavier", "atom", 1, 1, 0),
         (r"\mathrm{O^{2-}}", MINUS, "an ion", "", 1, 1, -2), (r"\mathrm{O_2}", COUNT, "a molecule", "of two atoms", 1, 2, 0),
         (r"\mathrm{2\,O}", MARK, "two atoms", "apart", 2, 1, 0), (r"\mathrm{2\,O_2}", MARK, "two molecules", "of two atoms", 2, 2, 0))


@figure("f4-02-corner-by-corner", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Six cards. O: one ball, an atom of oxygen. O with 18 at the upper left: one ball, a heavier atom. O with 2 minus at the "
            "upper right: one ball with a charge, an ion. O with 2 at the lower right: two balls that touch, a molecule. 2 O: two balls "
            "apart. 2 O2: two pairs of balls.")
def corner_by_corner(c):
    page(c, FULL, 1.75)
    for k, (tex, colour, one, two, many, atoms, charge) in enumerate(CARDS):
        x = 1.12 + 2.245 * k
        c.rounded_rect(x - 1.05, 0.1, x + 1.05, 4.35, 0.1, color="light", width=0.8)
        c.label((x, 3.75), tex, pos="center", color=colour, size="Large")
        for m in range(many):
            y = 2.3 + (0.42 if atoms == 2 else 0.0) * (2 * m - many + 1)
            for a in range(atoms):
                u = x + (0.33 * (2 * a - 1) if atoms == 2 else 0.55 * (2 * m - many + 1))
                el.atom(c, (u, y), "O", r=0.36, charge=charge)
        c.text((x, 1.1), STRUT + one, color="mutedtext")
        c.text((x, 0.6), STRUT + two, color="mutedtext")
