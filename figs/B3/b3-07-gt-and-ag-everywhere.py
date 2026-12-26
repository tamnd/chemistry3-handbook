"""B3, Chapter 7, fig:rnp-everywhere. Every GT and every AG in the gene of insulin, counted from data/B3/insulin-gene; the four that are used stand out."""

from _b3 import page, tint
from _b3_01 import words
from _b3_07 import BRANCH
from _b3_numbers import gene, pieces
from _b3_strand import gene_line
from chb.figlib import FULL, figure


@figure("b3-07-gt-and-ag-everywhere", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="The gene of insulin as a line with boxes. Above it a row of 70 short lines for GT, below it a row of 107 short lines for AG. They stand everywhere. Two in each row are long and red: those at the ends of the two introns.")
def everywhere(c):
    page(c, FULL, 2.3)
    text = gene()
    gt = [i + 1 for i in range(1430) if text[i:i + 2] == "GT"]
    ag = [i + 2 for i in range(1430) if text[i:i + 2] == "AG"]
    if (len(gt), len(ag)) != (70, 107):
        raise ValueError("not the numbers of the text")
    at = gene_line(c, 1.1, 2.9, 11.9, 0.4, names=False, marks=False)
    first, last = {pieces()[f"intron {k}"][0] for k in (1, 2)}, {pieces()[f"intron {k}"][1] for k in (1, 2)}
    for places, used, y, s, name in ((gt, first, 3.5, 1, "GT"), (ag, last, 2.3, -1, "AG")):
        words(c, 0.1, y + 0.25 * s, name, "right")
        words(c, 0.1, y + 0.75 * s, f"{len(places)} times", "right", "mutedtext")
        for n in sorted(places, key=lambda n: n in used):
            hot = n in used
            c.segment((at(n), y), (at(n), y + s * (1.05 if hot else 0.5)), color=BRANCH if hot else tint("#334155", 0.25), width=2.0 if hot else 0.9)
            if hot:
                words(c, at(n), y + 1.1 * s, f"{n - (0 if s > 0 else 1)}", "above" if s > 0 else "below", BRANCH)
