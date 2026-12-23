"""S14, Chapter 10, fig:ice-problem-strand. One strand of a piece of DNA with twelve letters, and the empty places of the other one."""

from _s14 import MARK, page

from chb.figlib import FULL, figure, tint

STRAND = "CGCGAATTCGCG"                            # drew1981: the piece of the crystal 1BNA
TONE = {"A": "#15803D", "T": "#BE123C", "G": "#4B5563", "C": "#1D4ED8"}


@figure("s14-10-problem-dna-strand", size=(FULL, 1.9), kind="drawing",
        alt="A row of twelve boxes with the letters C G C G A A T T C G C G hangs from a thick line. Under it is a second thick line with twelve empty boxes.")
def strand(c):
    page(c, FULL, 1.9)
    assert len(STRAND) == 12
    for y in (4.2, 0.55):
        c.segment((0.3, y), (13.16, y), color="#6B7280", width=5.0)
    for k, letter in enumerate(STRAND):
        x = 0.95 + 1.05 * k
        for y0, y1, y2 in ((4.2, 3.85, 2.75), (0.55, 0.9, 2.0)):
            c.segment((x, y0), (x, y1), color="#6B7280", width=2.4)
            top = y0 > 2
            c.polygon([(x - 0.42, y1), (x + 0.42, y1), (x + 0.42, y2), (x - 0.42, y2)], fill=tint(TONE[letter], 0.75) if top else "white", color=TONE[letter] if top else MARK, width=1.1)
        c.text((x, 3.3), letter)
