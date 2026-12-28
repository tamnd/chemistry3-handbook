"""Q2, Chapter 2, fig:lev-paragraph. A paragraph on a calculation, invented for the problem."""
from _q2_02 import FULL, card, figure, lines, page


@figure("q2-02-problem-methods-paragraph", size=(FULL, 2.0), kind="drawing",
        alt="A page with a paragraph: All structures were found by B3LYP-D4 in the set def2-SVP. Their energies were computed by B3LYP-D4 in the set def2-TZVP. For the product, which has more atoms, the smaller set was used "
            "also for the energy. All molecules have the charge 0 and no unpaired electrons. We used the program PySCF, version 2.14.")
def paragraph(c):
    page(c, FULL, 2.0)
    card(c, 0.6, 0.15, 12.85, 4.95, color="muted")
    lines(c, 1.1, 4.35, "All structures were found by B3LYP-D4 in the set def2-SVP. Their energies", "were computed by B3LYP-D4 in the set def2-TZVP. For the product, which",
          "has more atoms, the smaller set was used also for the energy. All molecules", "have the charge 0 and no unpaired electrons. We used the program PySCF,", "version 2.14.", step=0.75, pos="right")
