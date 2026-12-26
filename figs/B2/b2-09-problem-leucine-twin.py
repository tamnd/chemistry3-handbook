"""B2, Chapter 9: problem leucine twin."""

from _b2_09 import GREY, amino, page, words
from chb.figlib import FULL, figure, molecules


@figure("b2-09-problem-leucine-twin", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="On the left leucine as an ion, with an NH3 group at the carbon atom beside the acid group. On the right an empty frame "
            "with the word twin.")
def problem_leucine_twin(c):
    page(c, FULL, 1.9)
    amino(c, (2.3, 2.15), "leucine", bond=0.8)
    words(c, 3.6, 0.6, "leucine")
    molecules.reaction_arrow(c, (6.3, 2.5), "<=>", 0.9)
    c.rounded_rect(7.9, 0.95, 12.5, 4.3, 0.15, color=GREY, width=1.1, fill="white")
    words(c, 10.2, 0.6, "its twin")
