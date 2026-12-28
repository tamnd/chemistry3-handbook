"""B3, Chapter 10, fig:swi-check-weights. The states of another gene with the weights 1, 0.1 and 3."""

from _b3 import note, page
from _b3_01 import panel, words
from _b3_10 import BRAKE, GREY, WORKER, dna, place, polymerase, repressor
from chb.figlib import FULL, figure


@figure("b3-10-check-weights", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three panels: the empty start of a gene with the weight 1, the polymerase on it with 0.1, and the repressor on it with 3.")
def check_weights(c):
    page(c, FULL, 1.75)
    for k, (ink, t) in enumerate(((GREY, "1"), (WORKER, "0.1"), (BRAKE, "3"))):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.7, x + 4.25, 4.3, ink, 0.96)
        dna(c, x + 0.3, 2.15, 3.65)
        place(c, x + 1.67, 2.15, 1.0, WORKER, 0.2)
        place(c, x + 2.57, 2.15, 0.8, BRAKE, 0.2)
        if k == 1:
            polymerase(c, x + 2.0, 2.3, 1.05)
        if k == 2:
            repressor(c, x + 2.57, 2.28, 0.95)
        words(c, x + 2.12, 1.2, "weight " + t)
    note(c, 13.4, 0.25)
