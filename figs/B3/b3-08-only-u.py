"""B3, Chapter 8, fig:cdn-only-u. The message of 1961 with one letter, its chain, and the counts of the label. The two numbers are those of 27 May 1961 [@wikipedianirenbergmatthaei2026]."""

from _b3 import GREY, RNA, page, tint
from _b3_01 import lines, words
from _b3_08 import beads, ink, pale, word_strip
from chb.figlib import FULL, figure


@figure("b3-08-only-u", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A message of the letter U only goes into a machine, and a chain of six equal beads comes out, all phenylalanine. At the right two bars show the counts of the label in the protein: 70 without the message, too low to see, and 38,000 with it.")
def only_u(c):
    page(c, FULL, 2.55)
    word_strip(c, 0.2, 5.3, "U" * 18, w=0.36)
    words(c, 0.2, 6.05, "the message", "right")
    c.arrow((3.4, 4.75), (3.4, 4.1), color="ink", width=1.2)
    c.rounded_rect(1.3, 2.55, 5.6, 4.0, 0.5, fill=tint(RNA, 0.86), color=RNA, width=1.3)
    lines(c, 3.45, 3.48, ["extract of cells,", "with 20 amino acids"])
    c.arrow((3.4, 2.45), (3.4, 1.75), color="ink", width=1.2)
    beads(c, 1.0, 1.15, "FFFFFF", step=0.95, r=0.36)
    words(c, 0.2, 0.35, "the chain", "right")
    x, y, h = 9.0, 1.15, 4.1 / 40000
    for v in (0, 10000, 20000, 30000, 40000):
        c.segment((x, y + v * h), (13.2, y + v * h), color="#E5E7EB" if v else GREY, width=0.8)
        words(c, x - 0.1, y + v * h, f"{v:,}", "left")
    for u, v, t in ((10.1, 70, "no U"), (12.1, 38000, "only U")):
        c.polygon([(u - 0.5, y), (u + 0.5, y), (u + 0.5, y + max(v * h, 0.03)), (u - 0.5, y + max(v * h, 0.03))], fill=pale("F", 0.4), color=ink("F"), width=1.0)
        words(c, u, y + v * h, f"{v:,}", "above", gap=2)
        words(c, u, y - 0.4, t)
    words(c, 7.5, 6.05, "label in the protein, counts per mg", "right")
