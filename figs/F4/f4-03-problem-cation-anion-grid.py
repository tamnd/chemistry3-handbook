"""F4, Chapter 3, fig:sal-problem-grid. A grid of four positive and five negative ions with 20 empty fields."""

from _f4_grid import grid
from _f4_tags import page

from chb.figlib import WIDE, figure


@figure("f4-03-problem-cation-anion-grid", size=(WIDE, 1.75), aspect="auto", kind="graph",
        alt="A grid with 20 empty fields. The rows are for the ions of sodium with one plus charge, ammonium with one, calcium "
            "with two and aluminium with three. The columns are for chloride with one minus charge, nitrate with one, "
            "sulfide with two, sulfate with two and phosphate with three.")
def problem_cation_anion_grid(c):
    page(c, WIDE, 1.75)
    grid(c, 1.6, 3.7, 1.8, 0.88)
