"""B3, Chapter 2, fig:dhm-error. The ladder and the stack, and what each of them can explain."""

from _b3 import DNA, cross, hook, page, tint
from _b3_01 import panel, words
from _b3_02 import RISE_A, SOFT, WET, plates, seen
from chb.figlib import FULL, figure

FACTS = (("GCGCGC is firmer than GGGGGG", False, True), ("a helix with one cut strand is straight", False, True), ("A finds T, and not C", True, False))


@figure("b3-02-error-only-hydrogen-bonds", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Left a flat ladder with dotted lines in its rungs, right a stack of thick plates. Three facts stand below. The ladder has a cross at the first two, the order of the letters and the cut strand, and a hook at the third, the choice of the partner. The stack has two hooks and then a cross.")
def only_hydrogen_bonds(c):
    page(c, FULL, 3.2)
    for x, name, ink in ((8.3, "the ladder", WET), (11.8, "the stack", DNA)):
        panel(c, x - 1.6, 0.15, x + 1.6, 7.95, ink, 0.97)
        words(c, x, 7.5, name, colour=ink)
    for s in (-1, 1):
        c.segment((8.3 + 0.95 * s, 3.5), (8.3 + 0.95 * s, 7.05), color=DNA, width=2.6)
    for k in range(6):
        y = 3.8 + 0.6 * k
        c.segment((7.35, y), (8.1, y), color=DNA, width=1.8)
        c.segment((8.5, y), (9.25, y), color=SOFT, width=1.8)
        for d in ((-0.07, 0.07) if k % 2 else (-0.12, 0, 0.12)):
            c.segment((8.13, y + d), (8.47, y + d), color=WET, width=1.3, dash="dotted")
    plates(c, seen((11.8, 5.25), 0.128, 20, 14, 2.5 * RISE_A), 6)
    for k, (fact, ladder, stack) in enumerate(FACTS):
        y = 2.7 - 0.85 * k
        words(c, 0.2, y, fact, "right")
        if k < 2:
            c.segment((0.2, y - 0.42), (13.3, y - 0.42), color=tint(DNA, 0.8), width=0.7)
        for x, good in ((8.3, ladder), (11.8, stack)):
            (hook if good else cross)(c, x, y, 0.17)
    words(c, 0.2, 5.6, "Which picture can explain it?", "right")
