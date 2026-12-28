"""B3, Chapter 11, fig:gtl-map. The places of six words in the gene of insulin, counted in data/B3/insulin-gene each time the figure is drawn."""

import re

from _b3 import page
from _b3_01 import words
from _b3_11 import GREY, SEAM
from _b3_numbers import gene
from _b3_strand import gene_line
from chb.figlib import FULL, figure

WANT = {"CTGCAG": [112, 419, 1254, 1281], "GGGCCC": [165, 1235], "CCATGG": [237], "CAGCTG": [1335], "GAATTC": [], "GGATCC": []}


@figure("b3-11-map-of-our-gene", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="The gene of insulin as a line with three boxes for the exons. Under it six rows. CTGCAG has four marks, GGGCCC two, CCATGG and CAGCTG one each, and the rows of GAATTC and GGATCC are empty.")
def gene_map(c):
    page(c, FULL, 3.1)
    at = gene_line(c, 2.6, 6.55, 9.0)
    text = gene()
    for j, (word, want) in enumerate(WANT.items()):
        y = 4.75 - 0.78 * j
        found = [m.start() + 1 for m in re.finditer(f"(?={word})", text)]
        if found != want:
            raise ValueError(f"{word} stands at {found}")
        words(c, 0.15, y, rf"\texttt{{{word}}}", "right")
        c.segment((at(1), y), (at(1431), y), color=GREY, width=1.0)
        for n in found:
            c.segment((at(n), y - 0.2), (at(n), y + 0.2), color=SEAM, width=2.2)
        words(c, 13.3, y, {0: "none", 1: "one", 2: "two", 4: "four"}[len(found)], "left", "ink" if found else SEAM)
    words(c, at(1), 0.35, "letter 1", "right", "mutedtext")
    words(c, at(1431), 0.35, "1431", "left", "mutedtext")
