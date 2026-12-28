"""B3, Chapter 3, fig:pkg-problem-gel. An invented gel of a ring of 4200 pairs: from the cell, after a short and after a long time with an enzyme of type I. The bands have Lk = 400 (slowest) to 393; sample 1 has run as one fast band."""

from _b3 import DNA, EDGE, note, page, tint
from _b3_01 import lines, words
from chb.figlib import FULL, figure

RUN = [0.7, 1.18, 1.68, 2.18, 2.66, 3.1, 3.5, 3.86]                  # cm below the slot for 0 to 7 missing turns
SAMPLES = ((0, ()), (0, (0.55, 0.75, 0.95, 1.0, 0.95, 0.8, 0.6, 0.45)), (0, (1.0, 0.5, 0.14, 0, 0, 0, 0, 0)))


@figure("b3-03-problem-a-ring-in-a-gel", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Three lanes of a gel. Lane 1 has one thick band far down. Lane 2 has eight bands at equal steps like a ladder. Lane 3 has a thick band at the top, a thinner one below it and a faint third one.")
def gel(c):
    page(c, FULL, 2.75)
    top = 5.75
    c.polygon([(3.2, 0.75), (10.4, 0.75), (10.4, top), (3.2, top)], fill="#EEF3F8", color=EDGE, width=0.9)
    for j, (x, name) in enumerate(((4.5, "1"), (6.8, "2"), (9.1, "3"))):
        c.polygon([(x - 0.7, top - 0.28), (x + 0.7, top - 0.28), (x + 0.7, top - 0.12), (x - 0.7, top - 0.12)], fill="white", color=EDGE, width=0.8)
        words(c, x, 6.15, "sample " + name)
        if j == 0:
            y = top - 0.2 - 4.35
            c.polygon([(x - 0.7, y - 0.15), (x + 0.7, y - 0.15), (x + 0.7, y + 0.15), (x - 0.7, y + 0.15)], fill=DNA, color=None)
            continue
        for run, much in zip(RUN, SAMPLES[j][1], strict=True):
            if much:
                y, h = top - 0.2 - run, 0.03 + 0.12 * much
                c.polygon([(x - 0.7, y - h), (x + 0.7, y - h), (x + 0.7, y + h), (x - 0.7, y + h)], fill=tint(DNA, 0.75 * (1 - much)), color=None)
    c.arrow((2.5, 5.4), (2.5, 1.2), color=EDGE, width=1.1)
    lines(c, 2.25, 3.5, ["the DNA", "runs down"], "left", "mutedtext")
    c.arrow((11.1, top - 0.2 - RUN[0]), (9.95, top - 0.2 - RUN[0]), color=EDGE, width=0.9)
    lines(c, 11.2, top - 0.2 - RUN[0], ["ring", "without coils"], "right")
    note(c, 10.4, 0.35)
