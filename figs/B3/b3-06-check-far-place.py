"""B3, Chapter 6, fig:trx-check-far. The same gene in four cells: a far place before or behind the gene, its helper, and a bead on the start. Check question, invented."""

from _b3 import page, tint
from _b3_01 import panel, words
from _b3_06 import FACTOR, READ, SIGMA, bead, double
from chb.figlib import FULL, figure


def far(c, x, y, helper=True):
    c.segment((x - 0.4, y), (x + 0.4, y), color=SIGMA, width=6)
    if helper:
        c.circle((x, y + 0.42), 0.32, fill=tint(FACTOR, 0.55), color=FACTOR, width=1.1)


@figure("b3-06-check-far-place", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four panels, each with a line of DNA, a blue box for the gene and an orange far place. a: the far place lies 1000 pairs before the gene and has a round helper. b: the far place lies 50,000 pairs behind the gene and has a helper. c: the far place lies before the gene without a helper. d: the far place has a helper, but the start of the gene is wound on a grey bead.")
def check_far(c):
    page(c, FULL, 2.75)
    for k, name in enumerate("abcd"):
        x, y = 0.15 + 6.75 * (k % 2), 3.65 - 3.45 * (k // 2)
        panel(c, x, y, x + 6.5, y + 3.2)
        words(c, x + 0.3, y + 2.85, name)
        v = y + 1.15
        double(c, [(x + 0.3, v), (x + 3.0, v), (x + 6.2, v)], width=3.4)
        g = 1.4 if name == "b" else 4.2
        if name == "d":
            c.segment((x + 2.4, v), (x + 3.7, v), color=tint("#6B7280", 0.95), width=5)
            way = bead(c, x + 3.05, y + 1.75, 0.5)
            double(c, [(x + 1.6, v), (x + 2.3, v - 0.03), way[0]], width=3.4)
            double(c, [way[-1], (x + 3.75, v - 0.03), (x + 4.2, v)], width=3.4)
        c.rounded_rect(x + g, v - 0.22, x + g + 1.5, v + 0.22, 0.05, fill=READ, color=READ)
        words(c, x + g + 0.75, v, "gene", colour="white")
        c.arrow((x + g, v + 0.5), (x + g + 0.6, v + 0.5), color="ink", width=1.1)
        c.segment((x + g, v + 0.22), (x + g, v + 0.5), color="ink", width=1.1)
        far(c, x + (5.2 if name == "b" else 1.2), v, name != "c")
        words(c, x + 3.25, y + 0.35, "50,000 pairs behind the gene" if name == "b" else "1000 pairs before the gene", colour="mutedtext")
