"""B3, Chapter 10, fig:swi-summary. States, weights and shares, and what each change does to a weight."""

from _b3 import page
from _b3_01 import panel, words
from _b3_10 import AID, BRAKE, GREY, WORKER, dna, place, polymerase, repressor
from chb.figlib import FULL, figure

CHANGES = (("more repressors", r"$w_\mathrm{R}$ rises", BRAKE), ("a better place", r"$w_\mathrm{R}$ rises", BRAKE), ("a loop", r"$w_\mathrm{R}$ rises", BRAKE),
           ("sugar in the pocket", r"$w_\mathrm{R}$ falls", BRAKE), ("a helper beside it", r"$w_\mathrm{P}$ rises", AID))


@figure("b3-10-summary-switch", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Above, three states of the start of a gene with their weights: 1 for empty, w of the polymerase, and w of the repressor. Then the share of the polymerase as its weight over the sum. Below, a list: more repressors, a better place and a loop raise the weight of the repressor, sugar lowers it, and a helper raises the weight of the polymerase.")
def summary(c):
    page(c, FULL, 3.4)
    for k, (ink, t) in enumerate(((GREY, "$1$"), (WORKER, r"$w_\mathrm{P}$"), (BRAKE, r"$w_\mathrm{R} = \frac{n}{N}\,\mathrm{e}^{\Delta\varepsilon/RT}$"))):
        x = 0.15 + 4.45 * k
        panel(c, x, 5.0, x + 4.25, 8.45, ink, 0.96)
        dna(c, x + 0.3, 6.35, 3.65)
        place(c, x + 1.67, 6.35, 1.0, WORKER, 0.2)
        place(c, x + 2.57, 6.35, 0.8, BRAKE, 0.2)
        if k == 1:
            polymerase(c, x + 2.0, 6.5, 1.05)
        if k == 2:
            repressor(c, x + 2.57, 6.48, 0.95)
        c.text((x + 2.12, 5.55), t)
    panel(c, 0.15, 0.2, 6.0, 4.7, GREY, 0.97)
    words(c, 3.07, 4.25, "The gene can be read for the share")
    c.text((3.07, 3.2), r"$\dfrac{w_\mathrm{P}}{1 + w_\mathrm{P} + w_\mathrm{R}}$")
    words(c, 3.07, 2.05, "The repressor turns it down to")
    c.text((3.07, 1.1), r"$\dfrac{1}{1 + w_\mathrm{R}}$")
    for k, (a, b, ink) in enumerate(CHANGES):
        y = 4.25 - 0.88 * k
        words(c, 6.6, y, a, "right")
        c.arrow((9.9, y), (10.9, y), color=ink, width=1.1)
        c.text((11.2, y), b, pos="right", color=ink, gap=0)
        if k < 4:
            c.segment((6.6, y - 0.44), (13.35, y - 0.44), color="#D5D9DE", width=0.6)
