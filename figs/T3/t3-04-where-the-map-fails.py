"""T3, Chapter 4, fig:svt-map-fails. Seven liquids by their distance from the old solvent, and what the solids did."""

from _t3 import GREY, MASS, ROUND, STRUT, page, says, words
from _t3_04 import SEARCH, Paper, beside, dot

from chb.figlib import figure


@figure("t3-04-where-the-map-fails", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="Seven rows, one for each liquid, with a mark at its distance from the old solvent. Ethoxybenzene 2.3, anisole 5.5 and cyclohexanone 5.7 have a full mark: the solids dissolved. Methyl oleate 6.2, 2-ethylhexyl acetate 7.2, pentyl acetate 7.7 and butyl acetate 7.7 have an open mark: they did not. A dashed line between 5.7 and 6.2 is the border.")
def fails(c):
    page(c, 5.3, 3.1)
    p = Paper(c, (4.4, 12.4), (1.5, 6.75), (0, 9), (7, 0))
    p.bottom(range(0, 10, 1), "distance from the old solvent, $R_\\mathrm{a}$ in $\\sqrt{\\mathrm{MPa}}$")
    b = p.at((5.7 + 6.2) / 2, 0)[0]
    c.segment((b, 1.5), (b, 6.85), color=ROUND, width=1.1, dash="dashed")
    words(c, b, 7.2, "border", colour=ROUND)
    for k, (name, far, yes) in enumerate(SEARCH):
        q = p.at(far, k + 0.5)
        c.segment(p.at(0, k + 0.5), q, color=MASS if yes else GREY, width=1.4 if yes else 0.8)
        dot(c, q, "dot" if yes else "ring", MASS if yes else GREY, 0.12)
        c.text((4.2, q[1]), STRUT + name, pos="left", gap=0)
        beside(c, q if not yes or far < 5 else (q[0] - 0.1, q[1]), f"{far}", "right" if not yes or far < 5 else "above", 0.22 if not yes or far < 5 else 0.12)
    dot(c, (0.5, 7.2), "dot", MASS, 0.12)
    beside(c, (0.5, 7.2), "it dissolves", "right", 0.22)
    dot(c, (3.3, 7.2), "ring", GREY, 0.12)
    beside(c, (3.3, 7.2), "it does not", "right", 0.22)
    says(c, 13.2, 7.2, "measured in 2021")
