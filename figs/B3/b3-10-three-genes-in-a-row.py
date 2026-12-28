"""B3, Chapter 10, fig:swi-three-genes. The operon to scale. The lengths are three letters for each amino acid of the UniProt entries P00722, P02920, P07464 and P03023, without the stop words."""

from _b3 import RNA, page
from _b3_01 import wave, words
from _b3_10 import AID, BRAKE, GREY, WORKER, dna, gene, place
from chb.figlib import FULL, figure

LETTERS = (("splitting enzyme", 3 * 1024), ("door", 3 * 417), ("third", 3 * 203))
CM = 0.00191                                                             # for one letter


@figure("b3-10-three-genes-in-a-row", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A line of DNA with four genes as arrows. On the left the gene of the repressor with its own promoter. Then a promoter, a small place, and the genes of the splitting enzyme, the door and a third protein, 3072, 1251 and 609 letters long. One long message lies under the three.")
def three_genes(c):
    page(c, FULL, 2.1)
    y = 3.3
    dna(c, 0.1, y, 13.2)
    place(c, 0.42, y, 0.4, WORKER)
    w = 3 * 360 * CM
    gene(c, 0.7, y, w, "repressor", BRAKE)
    words(c, 0.7 + w / 2, y - 0.55, "1080", colour="mutedtext")
    place(c, 3.12, y, 0.4, WORKER, 0.22)
    place(c, 3.45, y, 0.16, BRAKE, 0.22)
    x = 3.6
    start = 3.36                                                          # the copy begins just before the place of the repressor
    for name, n in LETTERS:
        gene(c, x, y, n * CM, name)
        words(c, x + n * CM / 2, y - 0.55, str(n), colour="mutedtext")
        x += n * CM + 0.02
    for u, v, t, ink in ((3.12, 4.65, "promoter", WORKER), (3.45, 4.15, "place of the repressor", BRAKE)):
        c.segment((u, y + 0.25), (u, v - 0.02), color=ink, width=0.9)
        words(c, u + 0.08, v, t, "right")
    c.path(wave(start, 1.85, x - start, 0.08, 14, n=280), color=RNA, width=1.6)
    c.arrow((x - 0.05, 1.85), (x + 0.2, 1.85), color=RNA, width=1.6)
    words(c, (start + x) / 2, 1.35, "one message with three texts")
    words(c, 0.1, 0.45, "The numbers are letters.", "right", "mutedtext")
