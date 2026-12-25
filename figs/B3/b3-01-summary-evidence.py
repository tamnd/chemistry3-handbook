"""B3, Chapter 1, fig:tfp-summary. The questions of the chapter, how each was asked, and the doubt it left."""

from _b3 import DNA, GREY, PHOSPHORUS, PROTEIN, page
from _b3_01 import helix, panel, phage, scissors, words
from _b3_strand import FILL
from chb.figlib import FULL, figure

ROWS = (("Which substance is needed?", "an enzyme takes one away", "is a trace left?", PROTEIN), ("Which one goes in?", "a label follows it", "some coats stay", PHOSPHORUS),
        ("Is its order free?", "count the four letters", "no order seen yet", DNA), ("Can it be copied?", "two strands in one shape", "how does a cell do it?", GREY))


@figure("b3-01-summary-evidence", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four rows. An enzyme asks which substance is needed, a label asks which one goes in, a count of the letters asks whether the order is free, and the shape with two strands asks whether it can be copied. Beside each stands the doubt that is left.")
def summary_evidence(c):
    page(c, FULL, 3.0)
    for x, t in ((2.1, "the question"), (6.4, "how to ask"), (10.1, "the doubt that is left")):
        words(c, x, 7.2, t, "right", "mutedtext")
    for j, (ask, how, doubt, ink) in enumerate(ROWS):
        y = 6.05 - 1.68 * j
        panel(c, 0.1, y - 0.75, 13.4, y + 0.75, ink, 0.95)
        for x, t in ((2.1, ask), (6.4, how), (10.1, doubt)):
            words(c, x, y, t, "right")
    y = 6.05
    helix(c, 0.35, y - 0.15, 0.55, high=0.15, turns=0.6)
    helix(c, 1.2, y - 0.15, 0.55, high=0.15, turns=0.6)
    scissors(c, 1.05, y - 0.05, 0.42, -90, PROTEIN)
    phage(c, 1.05, y - 1.68 - 0.6, 0.6, thread=True)
    for k, a in enumerate("ATGC"):
        h = (0.88, 0.9, 0.62, 0.6)[k]
        c.polygon([(0.4 + 0.33 * k, y - 3.36 - 0.5), (0.66 + 0.33 * k, y - 3.36 - 0.5), (0.66 + 0.33 * k, y - 3.86 + h), (0.4 + 0.33 * k, y - 3.86 + h)], fill=FILL[a], color="#475569", width=0.6)
    helix(c, 0.35, y - 5.04, 1.45, high=0.32, turns=1.0)
