"""B3, Chapter 6, fig:trx-error-becomes. The wrong picture (the helix is changed into the thread and is gone) and the right one (the helix is on both sides)."""

from _b3 import DNA, RNA, cross, hook, page
from _b3_01 import helix, words
from chb.figlib import FULL, figure


@figure("b3-06-error-dna-becomes-rna", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Two rows. Above, marked with a cross: a helix of DNA, an arrow, and a single thread of RNA, with an empty dashed place where the helix was. Below, marked with a hook: a helix of DNA and loose letters, an arrow, and the same helix with a thread of RNA beside it.")
def error_becomes(c):
    page(c, FULL, 2.0)
    for y in (3.75, 1.2):
        helix(c, 1.2, y, 3.0)
        c.arrow((7.0, y), (8.0, y), color="ink", width=1.4)
    cross(c, 0.45, 3.75, 0.2)
    hook(c, 0.45, 1.2, 0.22)
    helix(c, 8.8, 4.05, 3.0, one=True)
    c.rounded_rect(8.7, 2.85, 11.9, 3.5, 0.08, fill="white", color="#9CA3AF", width=0.9, dash="dashed")
    words(c, 10.3, 3.17, "the helix is gone?", colour="mutedtext")
    for k in range(12):
        c.circle((4.75 + 0.33 * (k % 6), 1.05 + 0.32 * (k // 6) + 0.06 * (k % 3)), 0.09, fill=RNA, color=None)
    helix(c, 8.8, 0.8, 3.0)
    helix(c, 8.8, 1.7, 3.0, one=True)
    words(c, 2.7, 0.35, "DNA", colour=DNA)
    words(c, 5.6, 0.35, "letters", colour=RNA)
    words(c, 12.1, 0.8, "DNA", "right", DNA)
    words(c, 12.1, 1.75, "RNA", "right", RNA)
    words(c, 12.1, 4.1, "RNA", "right", RNA)
