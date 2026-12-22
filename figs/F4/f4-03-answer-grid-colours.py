"""F4, Chapter 3, fig:sal-answer-grid. The grid of the first problem with its 20 formulas, and the ratio as a colour."""

from _f4_grid import grid
from _f4_tags import page

from chb.figlib import FULL, figure


@figure("f4-03-answer-grid-colours", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="The grid with its answers. Sodium: NaCl, NaNO3, Na2S, Na2SO4, Na3PO4. Ammonium: NH4Cl, NH4NO3, (NH4)2S, (NH4)2SO4, "
            "(NH4)3PO4. Calcium: CaCl2, Ca(NO3)2, CaS, CaSO4, Ca3(PO4)2. Aluminium: AlCl3, Al(NO3)3, Al2S3, Al2(SO4)3, "
            "AlPO4. Fields with the same ratio have the same colour and the same words.")
def answer_grid_colours(c):
    page(c, FULL, 2.1)
    grid(c, 1.6, 4.55, 2.35, 1.12, answers=True)
