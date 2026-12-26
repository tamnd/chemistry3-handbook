"""M1, Chapter 9, fig:cop-problem-strip-of-chains. Three chains by lot from equal amounts with the pair 3 and 0.5. The reader counts."""

from _m1_09 import GREY, beads, draw_chain, key, page, words
from chb.figlib import FULL, figure

STRIPS = tuple(draw_chain(30, 0.5, 3, 0.5, seed) for seed in (1, 2, 3))


@figure("m1-09-problem-strip-of-chains", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="Three chains of thirty units each from one flask. Full beads are A, open beads are B.")
def problem_strip_of_chains(c):
    page(c, FULL, 2.0)
    for k, text in enumerate(STRIPS):
        beads(c, 1.2, 4.2 - 1.0 * k, text, step=0.385, r=0.14)
        words(c, 0.7, 4.2 - 1.0 * k, f"{k + 1}", colour=GREY)
    key(c, 1.2, 0.8)
