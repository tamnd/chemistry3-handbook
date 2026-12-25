"""B3, Chapter 1, fig:tfp-phage. A phage as a plan, and where its sulfur and its phosphorus are."""

from _b3 import DNA, GREY, PHOSPHORUS, PROTEIN, SULFUR, page
from _b3_01 import helix, lines, phage, star, words
from chb.figlib import FULL, figure


@figure("b3-01-phage-in-parts", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A phage stands on a cell with six legs and a tail. Its head has six sides and holds a long thread. The coat is protein with sulfur and no phosphorus. The thread is DNA with phosphorus and no sulfur.")
def phage_in_parts(c):
    page(c, FULL, 3.0)
    c.rounded_rect(3.6, -0.9, 9.9, 0.75, 0.4, fill="#F1F5E8", color="#64748B", width=1.4)
    words(c, 6.75, 0.32, "the cell")
    phage(c, 6.75, 0.85, 3.2)
    lines(c, 0.3, 6.3, ["\\textbf{the coat}: protein"], "right", PROTEIN)
    for k, (t, a) in enumerate((("sulfur in cysteine", 1), ("and methionine,", 0), ("no phosphorus", 0))):
        words(c, 0.3 if not a else 0.7, 5.75 - 0.45 * k, t, "right")
    star(c, 0.45, 5.75, SULFUR, 0.15)
    c.segment((3.9, 5.75), (5.35, 5.6), color=GREY, width=0.8)
    lines(c, 9.2, 5.0, ["\\textbf{the thread}: DNA"], "right", DNA)
    words(c, 9.6, 4.45, "phosphorus in each link,", "right")
    words(c, 9.2, 4.0, "no sulfur", "right")
    star(c, 9.35, 4.45, PHOSPHORUS, 0.15)
    helix(c, 9.3, 3.35, 3.4)
    c.segment((9.05, 4.95), (7.45, 5.4), color=GREY, width=0.8)
    words(c, 3.9, 3.0, "the tail", "left")
    c.segment((4.0, 3.0), (6.4, 2.9), color=GREY, width=0.8)
    words(c, 3.9, 1.9, "legs", "left")
    c.segment((4.0, 1.9), (4.9, 1.8), color=GREY, width=0.8)
