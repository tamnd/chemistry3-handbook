"""B2, Chapter 9: error protein burns clean."""

from _b2_09 import NITROGEN, RIGHT, WRONG, cross, hook, page, table, words
from chb.figlib import FULL, figure


@figure("b2-09-error-protein-burns-clean", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two tables of atoms. The left one is wrong. It has one alanine, and C goes to carbon dioxide, H to water, and N to a "
            "question mark. The right one is good. It has two alanine, and 6 C go to 5 carbon dioxide and 1 urea, 14 H go to 5 "
            "water and 1 urea, and 2 N go to 1 urea.")
def error_protein_burns_clean(c):
    page(c, FULL, 2.6)
    for x, t, f, rows in ((0.25, "one alanine", cross, [["C", "3", "3 CO₂"], ["H", "7", "water"], ["N", "1", "?"]]),
                          (6.95, "two alanine", hook, [["C", "6", "5 CO₂ and 1 urea"], ["H", "14", "5 H₂O and 1 urea"], ["N", "2", "1 urea"]])):
        ink = WRONG if f is cross else RIGHT
        wide = 6.25
        c.rounded_rect(x, 0.35, x + wide, 6.2, 0.15, color=ink, width=1.4, fill="white")
        f(c, x + 0.55, 5.65)
        words(c, x + wide / 2, 5.65, t)
        table(c, x + 0.25, 5.1, [1.1, 1.4, 3.25], [["atom", "goes in", "comes out in"], *rows], 0.85, colours={(3, 2): WRONG if f is cross else NITROGEN, (3, 0): NITROGEN, (3, 1): NITROGEN})
        words(c, x + wide / 2, 0.95, "an atom has disappeared" if f is cross else "all atoms are there", ink)
