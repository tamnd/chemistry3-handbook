"""B3, Chapter 11, fig:gtl-summary. The four questions: the word, the ends, the seam and the reader."""

from _b3 import DNA, PHOSPHORUS, PROTEIN, RIGHT, WRONG, cross, hook, page, tint
from _b3_01 import panel, scissors, words
from _b3_11 import GUEST, HOST, bar, chip
from chb.figlib import FULL, figure


@figure("b3-11-summary-cut-and-paste", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Four fields. 1, does the word stand there: GAATTC in a double strand, one place in 4096. 2, do the ends fit: two pieces with free ends AATT and TTAA. 3, who closes the seam: OH and phosphate side by side, and a ligase. 4, can the reader read it: the words yes, the signs and the introns no.")
def four(c):
    page(c, FULL, 2.7)
    box = [(0.1 + 6.7 * (k % 2), 3.5 - 3.35 * (k // 2)) for k in range(4)]
    for (x, y), t in zip(box, ("1. Does the word stand there?", "2. Do the ends fit?", "3. Who closes the seam?", "4. Can the reader read it?"), strict=True):
        panel(c, x, y, x + 6.5, y + 3.2)
        words(c, x + 0.3, y + 2.8, t, "right")
    x, y = box[0]
    bar(c, x + 0.5, x + 6.0, y + 1.1, gap=0.75, colour=HOST)
    c.polygon([(x + 2.45, y + 1.18), (x + 4.05, y + 1.18), (x + 4.05, y + 1.84), (x + 2.45, y + 1.84)], fill="#FFFFFF", color=None)
    words(c, x + 3.25, y + 1.47, "GAATTC")
    scissors(c, x + 2.68, y + 1.98, 0.4, -90)
    words(c, x + 3.25, y + 0.45, "one place in 4096 letters", colour="mutedtext")
    x, y = box[1]
    bar(c, x + 0.4, x + 1.8, y + 1.2, 0, -0.9, HOST, 0.5)
    bar(c, x + 4.7, x + 6.1, y + 1.2, 0.9, 0, GUEST, 0.5)
    words(c, x + 2.25, y + 1.52, "TTAA")
    words(c, x + 4.25, y + 1.42, "AATT")
    c.arrow((x + 2.95, y + 1.47), (x + 3.6, y + 1.47), color="ink", width=1.0, both=True)
    words(c, x + 3.25, y + 0.45, "they hold for a moment", colour="mutedtext")
    x, y = box[2]
    bar(c, x + 0.5, x + 6.0, y + 1.0, gap=0.7, colour=HOST)
    c.polygon([(x + 2.55, y + 1.55), (x + 3.95, y + 1.55), (x + 3.95, y + 1.85), (x + 2.55, y + 1.85)], fill=tint("#6B7280", 0.95), color=None)
    c.circle((x + 2.6, y + 1.7), 0.31, fill="#FFFFFF", color=DNA, width=1.1)
    words(c, x + 2.6, y + 1.7, "OH")
    c.circle((x + 3.9, y + 1.7), 0.31, fill=tint(PHOSPHORUS, 0.75), color=PHOSPHORUS, width=1.1)
    words(c, x + 3.9, y + 1.7, "P")
    c.arrow((x + 2.95, y + 1.7), (x + 3.55, y + 1.7), color="ink", width=1.0)
    words(c, x + 3.25, y + 0.45, "a ligase makes the bond, and it stays", colour="mutedtext")
    x, y = box[3]
    chip(c, x + 1.25, y + 1.75, "words", PROTEIN, 1.7)
    chip(c, x + 3.3, y + 1.75, "signs", GUEST, 1.7)
    chip(c, x + 5.35, y + 1.75, "introns", GUEST, 1.7)
    hook(c, x + 1.25, y + 1.05, 0.17, RIGHT)
    cross(c, x + 3.3, y + 1.05, 0.13, WRONG)
    cross(c, x + 5.35, y + 1.05, 0.13, WRONG)
    words(c, x + 3.25, y + 0.45, "a bacterium with a human gene", colour="mutedtext")
