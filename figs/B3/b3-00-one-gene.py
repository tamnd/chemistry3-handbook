"""B3, Preface, fig:b3-one-gene. The gene of insulin through the whole book, every line on the same scale: gene, first copy, message, chain, hormone."""

from _b3 import DNA, PROTEIN, RNA, STRUT, SULFUR, page, tint
from _b3_numbers import START, STOP, pieces
from chb.figlib import FULL, figure

X, SCALE, H = 0.3, 10.2 / 1431, 0.42            # centimetres for a letter
CHAPTERS = 12.3


def bar(c, a, b, y, ink, pale=0.0, h=H):
    x, z = X + SCALE * a, X + SCALE * b
    c.polygon([(x, y - h / 2), (z, y - h / 2), (z, y + h / 2), (x, y + h / 2)], fill=tint(ink, pale) if pale else ink, color=ink, width=0.8)


def cut(c, y, ink):
    """The gene or its first copy: exons as boxes, introns as a line, the text for the protein dark."""
    c.segment((X, y), (X + SCALE * 1431, y), color=ink, width=1.6)
    for name, (a, b) in pieces().items():
        if name.startswith("exon"):
            bar(c, a - 1, b, y, ink, 0.75)
            u, v = max(a, START), min(b, STOP)
            if u < v:
                bar(c, u - 1, v, y, ink)


def row(c, y, many, what, chapters, ink, x=X):
    c.text((x, y), STRUT + rf"\textbf{{{many}}} {what}", pos="right", color=ink, gap=0)
    c.text((CHAPTERS, y), STRUT + chapters, color="mutedtext", gap=0)


@figure("b3-00-one-gene", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Five lines under one another, all drawn to one scale. The gene of insulin: 1431 pairs of letters, with three boxes for the exons and two thin lines for the introns. "
            "Its first copy in RNA: 1431 letters. The message: the three boxes joined, 465 letters, of which 333 are the text for the protein. "
            "The chain: 110 amino acids, in four pieces of 24, 30, 35 and 21. Insulin: 51 amino acids in two chains with bridges of sulfur. A column on the right names the chapters.")
def one(c):
    page(c, FULL, 2.75)
    c.text((CHAPTERS, 6.62), STRUT + "chapters", color="mutedtext", gap=0)
    row(c, 6.15, "1431", "pairs of letters: the gene", "1 to 5", DNA)
    cut(c, 5.6, DNA)
    row(c, 4.85, "1431", "letters: the first copy, in RNA", "6", RNA)
    cut(c, 4.3, RNA)
    ends = [pieces()[n] for n in ("exon 1", "exon 2", "exon 3")]
    at = 0
    for a, b in ends:                                          # the exons slide together
        n = b - a + 1
        c.polygon([(X + SCALE * (a - 1), 4.05), (X + SCALE * b, 4.05), (X + SCALE * (at + n), 3.22), (X + SCALE * at, 3.22)], fill=tint(RNA, 0.93), color=None)
        at += n
    assert at == 465
    bar(c, 0, 465, 3.0, RNA, 0.75)
    bar(c, 59, 59 + 333, 3.0, RNA)
    row(c, 3.0, "465", "letters: the message, 333 of them for the protein", "7", RNA, X + SCALE * 465 + 0.25)
    at = 59
    for n, pale in ((24, 0.8), (30, 0), (35, 0.8), (21, 0)):
        bar(c, at, at + 3 * n, 1.9, PROTEIN, pale)
        at += 3 * n
    row(c, 1.9, "110", "amino acids: the chain, three letters for each", "8, 9", PROTEIN, X + SCALE * 465 + 0.25)
    b0, a0 = 59 + 72, 59 + 72                                  # chain B above, chain A below it
    bar(c, b0, b0 + 90, 0.95, PROTEIN, h=0.3)
    bar(c, a0, a0 + 63, 0.35, PROTEIN, h=0.3)
    for k in (18, 57):
        c.segment((X + SCALE * (b0 + k), 0.8), (X + SCALE * (a0 + k), 0.5), color=SULFUR, width=2.0)
    row(c, 0.65, "51", "amino acids: insulin, two chains and their bridges", "milestone", PROTEIN, X + SCALE * 465 + 0.25)
