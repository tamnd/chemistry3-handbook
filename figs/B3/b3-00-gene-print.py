"""B3, Tables, fig:b3-gene-print-1 and fig:b3-gene-print-2. All 1431 letters of the insulin gene from data/B3/insulin-gene, the
pieces that stay on a pale ground, and under each word of the text its amino acid."""

from _b3 import GREY, PROTEIN, RNA, STRUT, page, tint
from _b3_numbers import CODE, START, STOP, gene, pieces, protein
from chb.figlib import FULL, figure

LINE, STEP, GAP, FIRST = 60, 0.193, 0.11, 1.12          # letters in a line, centimetres for a letter and for a gap, the first letter
ROW, HIGH = 0.66, 3.35
STAY = [pieces()[name] for name in ("exon 1", "exon 2", "exon 3")]
MESSAGE = [n for a, b in STAY for n in range(a, b + 1)]                     # the letters of the message, counted in the gene
TEXT = [n for n in MESSAGE if START <= n <= STOP]
WORDS = {TEXT[3 * k + 1]: CODE["".join(gene()[n - 1] for n in TEXT[3 * k:3 * k + 3])] for k in range(len(TEXT) // 3)}
assert "".join(WORDS[n] for n in sorted(WORDS)) == protein() + "*", "the words of the figure do not give the protein"


def across(k):
    """The middle of the letter k of a line, k from 0 to 59."""
    return FIRST + STEP * k + GAP * (k // 10)


def ground(c, a, b, y, ink, pale):
    x, z = across(a) - STEP / 2, across(b) + STEP / 2
    c.polygon([(x, y - 0.16), (z, y - 0.16), (z, y + 0.18), (x, y + 0.18)], fill=tint(ink, pale), color=None)


def print_page(c, rows):
    page(c, FULL, HIGH)
    dna = gene()
    for i, line in enumerate(rows):
        y = HIGH * 2.54 - 0.3 - ROW * i
        first = LINE * line + 1
        last = min(first + LINE - 1, len(dna))
        c.text((0.85, y), STRUT + str(first), pos="left", size="footnotesize", color="mutedtext", gap=0)
        for a, b in STAY:
            u, v = max(a, first), min(b, last)
            if u <= v:
                ground(c, u - first, v - first, y, RNA, 0.86)
                p, q = max(u, START), min(v, STOP)
                if p <= q:
                    ground(c, p - first, q - first, y, PROTEIN, 0.72)
        for n in range(first, last + 1):
            stays = any(a <= n <= b for a, b in STAY)
            c.text((across(n - first), y), STRUT + dna[n - 1], size="footnotesize", color="ink" if stays else GREY, gap=0)
            if n in WORDS:
                c.text((across(n - first), y - 0.31), STRUT + (r"\textbf{stop}" if WORDS[n] == "*" else rf"\textbf{{{WORDS[n]}}}"), size="footnotesize", color=PROTEIN, gap=0)


ALT = "Letters {} to {} of the insulin gene, sixty in a line. {} The letters are those of the table on the milestone page."


@figure("b3-00-gene-print-1", size=(FULL, HIGH), aspect="auto", kind="map",
        alt=ALT.format(1, 720, "The letters 1 to 42 and 222 to 425 stay in the message. The text begins with ATG at letter 239, and one amino acid stands under each word."))
def upper(c):
    print_page(c, range(12))


@figure("b3-00-gene-print-2", size=(FULL, HIGH), aspect="auto", kind="map",
        alt=ALT.format(721, 1431, "The letters 1213 to 1431 stay in the message. The text ends with TAG at letter 1358, and one amino acid stands under each word."))
def lower(c):
    print_page(c, range(12, 24))
