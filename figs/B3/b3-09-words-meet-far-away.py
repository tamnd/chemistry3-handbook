"""B3, Chapter 9, fig:rbs-far-away. The word is tested in the small half, and the bond is made in the large one, 8 nm above it."""

from _b3 import EDGE, RNA, page
from _b3_01 import lines, words
from _b3_09 import LARGE, SMALL, chain, message, place, ribosome, trna
from _b3_strand import end
from chb.figlib import FULL, figure

TEXT = "GCCCUGUGGAUGCGC"


@figure("b3-09-words-meet-far-away", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A ribosome with a message. Two transfer RNAs stand side by side on their words CUG and UGG in the small half. Their loaded ends meet in the large half, where a chain of three beads and a single bead are. A line beside them says 8 nanometres.")
def far_away(c):
    page(c, FULL, 3.0)
    x, y = 6.6, 1.85
    ribosome(c, x, y, 1.12)
    at = message(c, x, y, TEXT, 3, frames=False)
    end(c, at[0] - 0.4, y - 0.2, "5", "left")
    end(c, at[-1] + 0.4, y - 0.2, "3", "right")
    p = trna(c, x, y, "P", "CUG", 1.05)
    a = trna(c, x, y, "A", "UGG", 1.05)
    chain(c, p[0], p[1] + 0.24, "MAL")
    chain(c, a[0] + 0.1, a[1] + 0.24, "W")
    u = x + 4.15
    for v, w in ((y + 0.52, place(x, "A") + 0.75), (a[1] + 0.24, a[0] + 0.5)):
        c.segment((w, v), (u + 0.1, v), color=EDGE, width=0.8, dash="dotted")
    c.arrow((u, y + 0.52), (u, a[1] + 0.24), color=EDGE, width=1.0, both=True)
    words(c, u + 0.15, y + 2.0, "8 nm", "right")
    lines(c, 0.1, a[1] + 0.75, ("here the bond is made:", "the large half"), "right", LARGE)
    c.segment((3.45, a[1] + 0.55), (p[0] - 0.4, p[1] + 0.3), color=LARGE, width=0.9)
    lines(c, 0.1, y + 0.55, ("here the word", "is tested:", "the small half"), "right", SMALL)
    c.segment((2.35, y + 0.3), (place(x, "P") - 0.7, y + 0.3), color=SMALL, width=0.9)
    words(c, at[-1] + 0.1, y - 0.62, "message", "center", RNA)
