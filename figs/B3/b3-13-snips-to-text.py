"""B3, Chapter 13, fig:sqc-snips-to-text. Seven invented reads of the insulin gene, letters 327 to 356, in order, with one wrong letter."""

from _b3 import WRONG, note
from _b3_01 import words
from _b3_12 import page
from _b3_13 import NEW, tiles
from chb.figlib import FULL, figure

READS = ((0, 13), (4, 14), (9, 13), (12, 14), (15, 12), (18, 12), (20, 10))
AT, FALSE = 16, "A"        # read 4 has an A in the column 16, where the text has another letter


@figure("b3-13-snips-to-text", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Seven rows of coloured letters, each one a little farther to the right than the one above, so that the same letters stand below each other. In one column four rows cross; three of them have G, and one has A in a red frame. Below, after a line, the finished text of 30 letters with a G in that column.")
def snips_to_text(c):
    page(c, FULL, 2.7)
    text, s, x, y = NEW[:30], 0.41, 1.0, 6.35
    if text[AT] != "G":
        raise ValueError("the column of the vote has changed")
    for r, (a, n) in enumerate(READS):
        row = text[a:a + n]
        bad = ()
        if r == 3:
            row, bad = row[:AT - a] + FALSE + row[AT - a + 1:], (AT - a,)
        tiles(c, x + a * s, y - 0.62 * r, row, s, wrong=bad)
        words(c, x + a * s - 0.12, y - 0.62 * r, str(r + 1), "left", "mutedtext")
    low = y - 0.62 * 6 - 0.45
    c.segment((x, low), (x + 30 * s, low), color="ink", width=1.0)
    tiles(c, x, low - 0.55, text, s)
    words(c, x - 0.12, low - 0.55, "text", "left")
    u = x + (AT + 0.5) * s
    c.arrow((u, low - 1.35), (u, low - 0.85), color=WRONG, width=1.4)
    votes = [text[AT] for r, (a, n) in enumerate(READS) if a <= AT < a + n]
    words(c, u + 0.25, low - 1.2, f"{len(votes) - 1} say G, one says A", "right", WRONG)
    note(c, 13.35, 6.4)
