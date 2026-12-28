"""B3, Chapter 14, fig:cpr-enemies. A list with four pieces, and three phages in whose DNA the same text stands. Invented for this page."""

from _b3 import DNA, EDGE, page, tint
from _b3_01 import phage, words
from _b3_14 import INKS, blocks, field
from chb.figlib import FULL, figure


@figure("b3-14-list-of-old-enemies", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Above, the list of a bacterium: grey repeats with an orange, a blue, a white and a green piece between them. The white one bears a question mark. Below stand three phages with a line of DNA each, and in each line one stretch has the colour of a piece of the list. Lines join equal colours.")
def enemies(c):
    page(c, FULL, 2.7)
    pieces = [INKS[0], INKS[1], None, INKS[2]]
    mid = blocks(c, 1.0, 5.45, pieces, 1.05, 1.5, 0.6)
    words(c, 0.5, 6.35, "newest", "right", "mutedtext")
    words(c, 12.95, 6.35, "oldest", "left", "mutedtext")
    c.arrow((11.3, 6.35), (2.35, 6.35), color=EDGE, width=0.9)
    for k, (x, m, u) in enumerate(((1.15, 0, 2.7), (5.75, 1, 6.75), (10.3, 3, 12.2))):
        ink = pieces[m]
        phage(c, x, 0.75, 0.95)
        a, b = x + 0.65, x + 3.05
        c.segment((a, 1.85), (b, 1.85), color=DNA, width=1.6)
        field(c, u - 0.38, u + 0.38, 1.85, 0.4, tint(ink, 0.35), ink)
        c.segment((u, 2.08), (mid[m], 5.18), color=ink, width=1.0, dash="dashed")
        words(c, x + 1.85, 1.2, f"phage {k + 1}")
    words(c, mid[2], 4.75, "no partner known", colour="mutedtext")
