"""B3, Chapter 1, fig:tfp-three-jobs. The three jobs of a gene and what each asks of a molecule."""

from _b3 import DNA, EDGE, GREY, PROTEIN, WATER, page
from _b3_01 import lines, panel, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


def row(c, x, y, letters, w=0.36):
    for k, a in enumerate(letters):
        c.rounded_rect(x + k * w, y - 0.17, x + k * w + w - 0.05, y + 0.17, 0.04, fill=FILL[a], color=EDGE, width=0.5)


@figure("b3-01-what-a-gene-must-do", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Three panels. To last: a chain in warm water stays whole. To be copied: a chain with its mould gives a second chain. To come in many kinds: three chains with the same units in different orders. Below each panel stands what it asks of a molecule.")
def what_a_gene_must_do(c):
    page(c, FULL, 2.55)
    asks = (["strong bonds that react", "slowly with water"], ["a shape that can be", "a mould for its own kind"], ["a long chain with a", "free order of units"])
    for k, (title, ask) in enumerate(zip(("It must last", "It must be copied", "It must come in many kinds"), asks, strict=True)):
        x = 0.1 + 4.5 * k
        panel(c, x, 1.55, x + 4.35, 6.3, (WATER, PROTEIN, DNA)[k], 0.7 if k == 0 else 0.94)
        words(c, x + 2.18, 5.85, title)
        lines(c, x + 2.18, 1.0, ask)
    row(c, 0.68, 3.75, "GATTACAGC")
    for a in (0.7, 1.7, 2.7, 3.6):
        c.path([(a + 0.09 * (j % 2), 4.45 + 0.13 * j) for j in range(6)], color="#B45309", width=1.0)
    for a, b in ((0.9, 2.9), (1.9, 2.55), (2.9, 2.95), (3.7, 2.45), (1.2, 2.1), (2.5, 2.05)):
        c.circle((a, b), 0.13, fill="#BE123C", color=None)
        for d in (-0.11, 0.11):
            c.circle((a + d, b - 0.12), 0.075, fill="white", color=GREY, width=0.6)
    row(c, 5.85, 5.0, "GATTAC")
    c.arrow((6.92, 4.72), (6.92, 4.08), color=EDGE)
    row(c, 5.85, 3.8, "GATTAC")
    row(c, 5.85, 3.42, "CTAATG")
    c.arrow((6.5, 3.15), (5.9, 2.55), color=EDGE)
    c.arrow((7.35, 3.15), (7.95, 2.55), color=EDGE)
    row(c, 4.75, 2.2, "GATTAC", 0.3)
    row(c, 6.95, 2.2, "GATTAC", 0.3)
    for y, w in ((4.95, "GATTACAGC"), (4.2, "CAGATCGTA"), (3.45, "TTGACACGA"), (2.7, "ACGTAGCAT")):
        row(c, 9.68, y, w)
    words(c, 11.28, 2.1, "...")
