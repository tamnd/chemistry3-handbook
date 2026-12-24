"""B1, Chapter 12, fig:dna-other-strand. A strand of eight letters and four strands that offer themselves."""

from _b1 import page
from _b1_12 import DNA, GREY, SECOND, heading, say, tile
from chb.figlib import FULL, figure

H = 2.55
STRAND = "ACCGTGAG"
OFFERS = (("A", "TGGCACTC"), ("B", "CTCACGGT"), ("C", "CTCATGGT"), ("D", "ACCGTGAG"))


def row(c, x, y, letters, colour, wide, high):
    say(c, x - 0.15, y, r"5$'$", GREY, "left")
    for k, letter in enumerate(letters):
        tile(c, (x + (wide + 0.05) * k, y), letter, colour, high, wide)
    say(c, x + (wide + 0.05) * len(letters) + 0.1, y, r"3$'$", GREY, "right")


@figure("b1-12-check-other-strand", size=(FULL, H), kind="drawing",
        alt="Above, a strand of eight letters from 5 prime to 3 prime, A C C G T G A G. Below, four strands, all from 5 prime to 3 prime. A, T G G C A C T C. B, C T C A C G G T. C, C T C A T G G T. D, A C C G T G A G.")
def f(c):
    page(c, FULL, H)
    say(c, 0.3, 5.75, "the strand", GREY, "right")
    row(c, 3.6, 5.75, STRAND, DNA, 0.95, 0.85)
    c.segment((0.3, 4.8), (13.16, 4.8), color="light", width=0.8)
    for k, (name, letters) in enumerate(OFFERS):
        x, y = 1.35 + 6.65 * (k % 2), 3.35 - 2.1 * (k // 2)
        heading(c, x - 0.8, y + 0.8, name)
        row(c, x, y, letters, SECOND, 0.56, 0.7)
