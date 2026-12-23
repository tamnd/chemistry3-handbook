"""P4, Chapter 3, fig:hon-check-report. An invented sentence with a constant and little else."""

from _p4_03 import WIDE, card, page

from chb.figlib import figure

WORDS = ("“At room temperature the dye was gone", "after some time. The rate constant was", "found to be 0.01234567 per second",
         "(± 0.00000012, r² = 0.9998).”")


@figure("p4-03-check-report", size=(WIDE, 1.25), kind="story",
        alt="A card with an invented sentence: At room temperature the dye was gone after some time. The rate constant was found to be 0.01234567 per "
            "second, plus or minus 0.00000012, r squared = 0.9998.")
def sentence(c):
    page(c, WIDE, 1.25)
    card(c, 0.6, 0.1, 10.2, 3.05, color="muted")
    for i, w in enumerate(WORDS):
        c.text((5.4, 2.58 - 0.66 * i), w, pos="center")
