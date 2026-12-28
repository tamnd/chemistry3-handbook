"""B3, Chapter 8, fig:cdn-data-insulin. The first 20 words of the gene of insulin, with an empty line for the reader. The letters come from data/B3/insulin-gene."""

from pathlib import Path

from _b3 import page
from _b3_01 import words
from _b3_08 import word_strip
from _b3_strand import end
from chb.figlib import FULL, figure

GENE = "".join((Path(__file__).resolve().parents[2] / "data/B3/insulin-gene/extract/gene.txt").read_text(encoding="utf-8").split())
START = GENE.index("ATGGCCCTG")


@figure("b3-08-data-insulin-read", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two rows of ten words with a frame below each: ATG GCC CTG TGG ATG CGC CTC CTG CCC CTG and CTG GCG CTG CTG GCC CTC TGG GGA CCT GAC. Below each word is an empty circle; only the first one has the sign M.")
def insulin_read(c):
    page(c, FULL, 2.5)
    for row in range(2):
        y = 5.4 - 2.95 * row
        first = START + 30 * row
        end(c, 0.75, y, "5", "left") if row == 0 else None
        mid = word_strip(c, 0.85, y, GENE[first:first + 30], w=0.405)
        for k, m in enumerate(mid):
            c.circle((m, y - 0.95), 0.34, fill="white", color="#6B7280", width=1.1)
            words(c, m, y + 0.52, str(10 * row + k + 1), colour="mutedtext")
            if row == 0 and k == 0:
                words(c, m, y - 0.95, "M")
