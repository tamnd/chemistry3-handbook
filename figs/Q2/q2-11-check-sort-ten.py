"""Q2, Chapter 11, fig:chg-check-sort. Ten results of one run, to be sorted."""

from _q2_11 import FULL, GREY, page, rect, words

from chb.figlib import figure


@figure("q2-11-check-sort-ten", size=(FULL, 2.1), kind="drawing",
        alt="Ten cards with numbers from 1 to 10. 1 dipole moment. 2 charge of the oxygen atom. 3 length of the CO bond. 4 energy of the highest filled level. 5 density "
            "half way between carbon and oxygen. 6 electrons in the overlap of carbon and oxygen. 7 energy of the ion minus energy of the molecule. 8 height of the hill "
            "when the methyl group turns. 9 share of the oxygen atom in one orbital. 10 potential 300 picometres from the oxygen atom.")
def fig(c):
    page(c, FULL, 2.1)
    ten = ("dipole moment", "charge of the oxygen atom", "length of the CO bond", "energy of the highest filled level", "density half way from C to O",
           "electrons in the overlap of C and O", "energy of the ion minus molecule", "hill when the methyl group turns", "part of oxygen in one orbital", "potential 300 pm from oxygen")
    for i, s in enumerate(ten):
        x, y = 0.1 + 6.75 * (i // 5), 4.35 - 1.02 * (i % 5)
        rect(c, x, y, x + 6.5, y + 0.8, color=GREY, width=0.8)
        rect(c, x, y, x + 0.8, y + 0.8, color=GREY, fill=GREY, k=0.8, width=0.8)
        words(c, x + 0.4, y + 0.4, str(i + 1))
        words(c, x + 0.95, y + 0.4, s, pos="right", gap=0)
