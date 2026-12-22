"""F4, Chapter 1, fig:nam-two-words. Two first words and two second words give four names and four formulas."""

from _f4_old_names import MARK, MINUS, PLUS, STRUT, page, tint
from _f4_tags import tag

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ACIDS = (("sulfate", r"SO4^2-", 2), ("muriate", "Cl-", 1))
BASES = (("de soude", "Na+", 1), ("de zinc", "Zn^2+", 2))
CELLS = {(0, 0): ("Na2SO4", "sel de Glauber"), (0, 1): ("ZnSO4", "vitriol blanc"), (1, 0): ("NaCl", "sel marin"), (1, 1): ("ZnCl2", "beurre de zinc")}
# the charges cancel: number of + ions times their charge = number of - ions times theirs
for (i, j), (f, _) in CELLS.items():
    n, m = {"Na2SO4": (2, 1), "ZnSO4": (1, 1), "NaCl": (1, 1), "ZnCl2": (1, 2)}[f]
    assert n * BASES[j][2] == m * ACIDS[i][2]


@figure("f4-01-two-word-names", size=(FULL, 2.5), aspect="auto", kind="map",
        alt="A grid. The rows are the first words sulfate and muriate, the columns the second words de soude and de zinc. The four "
            "cells: sulfate de soude, Na2SO4, once sel de Glauber; sulfate de zinc, ZnSO4, once vitriol blanc; muriate de soude, "
            "NaCl, once sel marin; muriate de zinc, ZnCl2, once beurre de zinc.")
def two_word_names(c):
    page(c, FULL, 2.5)
    for j, (word, ion, _) in enumerate(BASES):
        tag(c, 5.0 + 4.7 * j, 5.35, r"\textit{" + word + "}", 2.2, PLUS, h=0.7)
        c.label((7.95 + 4.7 * j, 5.7), ch.tex(ion, ""), pos="center", color=PLUS)
    for i, (word, ion, _) in enumerate(ACIDS):
        y = 2.85 - 2.6 * i
        tag(c, 0.2, y + 0.9, r"\textit{" + word + "}", 2.1, MINUS, h=0.7)
        c.label((3.05, y + 1.25), ch.tex(ion, ""), pos="center", color=MINUS)
        for j in range(2):
            formula, old = CELLS[i, j]
            x = 4.1 + 4.7 * j
            c.rounded_rect(x, y, x + 4.55, y + 2.3, 0.1, color="muted", width=0.8, fill=tint(MARK, 0.93))
            c.text((x + 2.27, y + 1.83), STRUT + r"\textit{" + word + " " + BASES[j][0] + "}", color=MARK)
            c.label((x + 2.27, y + 1.15), ch.tex(formula, ""), pos="center")
            c.text((x + 2.27, y + 0.43), STRUT + "once " + r"\textit{" + old + "}", color="mutedtext")
