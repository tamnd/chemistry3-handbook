"""F4, Chapter 3, fig:sal-bracket. Magnesium hydroxide with and without its bracket, and the atoms that each one counts."""

from _f4_tags import cross, hook, page

from chb.figlib import WIDE, figure
from chb.figlib import elements as el

COLOURS = "real"


@figure("f4-03-bracket-or-not", size=(WIDE, 1.6), aspect="auto", kind="drawing",
        alt="Two formulas with the atoms that they count. Mg(OH)2 with the bracket: one Mg, two O and two H, marked as "
            "right. MgOH2 without the bracket: one Mg, one O and two H, marked as wrong.")
def bracket_or_not(c):
    page(c, WIDE, 1.6)
    for y, tex, atoms, mark in ((3.0, r"\mathrm{Mg(OH)_2}", ("Mg", "O", "H", "O", "H"), hook),
                                (1.05, r"\mathrm{MgOH_2}", ("Mg", "O", "H", "H"), cross)):
        mark(c, 0.6, y)
        c.label((2.2, y), tex, pos="center")
        c.arrow((3.45, y), (4.15, y), color="muted", width=1.2)
        x = 5.0
        for k, s in enumerate(atoms):
            r = {"Mg": 0.42, "O": 0.36, "H": 0.27}[s]
            x += r if k else 0
            el.atom(c, (x, y), s, r=r)
            x += r + (0.32 if s == "Mg" or (s == "H" and mark is hook) else 0.0)
