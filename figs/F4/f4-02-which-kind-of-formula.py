"""F4, Chapter 2, fig:sym-which. One question decides what a formula counts, with three substances for each answer."""

from _f4_signs import COUNT, MARK, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ENDS = ((0.2, MARK, "molecular formula", "the count of atoms", (("O2", "a gas"), ("H2O", "a liquid"), ("C6H12O6", "a sugar"))),
        (6.96, COUNT, "formula unit", "the smallest ratio", (("NaCl", "ions"), ("SiO2", "a net"), ("Fe", "a metal"))))


@figure("f4-02-which-kind-of-formula", size=(FULL, 2.3), aspect="auto", kind="map",
        alt="A tree with one question: are the atoms in small groups, each with an end? Yes leads to the molecular formula, the count of "
            "atoms, as in O2, H2O and C6H12O6. No leads to the formula unit, the smallest ratio, as in the ions of NaCl, the net of "
            "SiO2 and the metal Fe.")
def which_kind_of_formula(c):
    page(c, FULL, 2.3)
    c.rounded_rect(2.9, 4.45, 10.56, 5.6, 0.12, fill=tint("muted", 0.9), color="muted", width=0.9)
    c.text((6.73, 5.27), STRUT + "Are the atoms in small groups,")
    c.text((6.73, 4.8), STRUT + "each with an end?")
    for x, colour, name, words, three in ENDS:
        m = x + 3.15
        c.arrow((m, 4.4), (m, 3.42), color=colour, width=1.6)
        c.text((m + 0.5, 3.92), STRUT + ("yes" if x < 3 else "no"), color=colour)
        c.rounded_rect(x, 0.2, x + 6.3, 3.35, 0.12, fill=tint(colour, 0.88), color=colour, width=1.2)
        c.text((m, 2.95), STRUT + name, color=colour)
        c.text((m, 2.42), STRUT + words)
        for k, (f, note) in enumerate(three):
            u = x + 1.15 + 2.0 * k
            c.label((u, 1.4), ch.tex(f), pos="center")
            c.text((u, 0.75), STRUT + note, color="mutedtext")
