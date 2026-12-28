"""B3, Chapter 13, fig:sqc-undone. One round of the method with dots: add one letter with cap and dye, look, free the end. No reagents are named."""

from _b3 import GREY
from _b3_01 import panel, words
from _b3_12 import page
from _b3_13 import tiles
from chb.figlib import FULL, figure

S = 0.5
CAP = "#1F2937"


def pair(c, x, y, new, cap=False, dye=False):
    """A pattern with six letters, ACGTGA from its 3' end, and the new letters under it."""
    tiles(c, x, y + 0.75, "ACGTGA", S)
    tiles(c, x, y, "TGCACT"[:new], S)
    end = x + new * S
    if cap:
        c.polygon([(end, y - 0.25), (end + 0.16, y - 0.25), (end + 0.16, y + 0.25), (end, y + 0.25)], fill=CAP, color=None)
    if dye:
        c.segment((end - S / 2, y - 0.25), (end - S / 2, y - 0.55), color=GREY, width=1.0)
        c.circle((end - S / 2, y - 0.72), 0.2, fill=dye, color="#A16207", width=0.8)


@figure("b3-13-stopper-that-can-be-undone", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three boxes in a circle of arrows. In the first one a third letter, C, has been added to a new chain; it has a black cap at its end and a blue dye. In the second one the dye lights up and an eye of a camera looks at it. In the third one the cap and the dye are gone. An arrow leads back to the first box, with the words: the next round.")
def undone(c):
    page(c, FULL, 2.9)
    for k, title in enumerate(("add one", "look", "free the end")):
        x = 0.1 + 4.65 * k
        panel(c, x, 1.45, x + 4.1, 7.2, GREY, 0.97)
        words(c, x + 2.05, 6.8, title)
        pair(c, x + 0.55, 4.6, 3, k < 2, "#2563EB" if k < 2 else False)
        if k < 2:
            c.arrow((x + 4.15, 4.4), (x + 4.6, 4.4), color="ink", width=1.5)
    words(c, 2.15, 2.6, "with a cap and a dye", colour="mutedtext")
    words(c, 2.15, 2.1, "no second letter can follow", colour="mutedtext")
    m = (4.75 + 0.55 + 2.5 * S, 3.88)
    for u, v in ((-0.42, 0.1), (-0.38, -0.25), (0.42, 0.1), (0.38, -0.25)):
        c.segment((m[0] + 0.7 * u, m[1] + 0.7 * v), (m[0] + 1.35 * u, m[1] + 1.35 * v), color="#2563EB", width=1.4)
    c.rounded_rect(m[0] - 0.55, 2.45, m[0] + 0.55, 3.05, 0.08, fill="#374151", color=None)
    c.polygon([(m[0] - 0.22, 3.05), (m[0] + 0.22, 3.05), (m[0] + 0.3, 3.25), (m[0] - 0.3, 3.25)], fill="#374151", color=None)
    words(c, 6.8, 2.1, "blue: this is a C", colour="mutedtext")
    words(c, 11.45, 2.6, "cap and dye come off", colour="mutedtext")
    words(c, 11.45, 2.1, "the 3′ end has its OH again", colour="mutedtext")
    c.path([(11.45, 1.4), (11.45, 0.75), (2.15, 0.75)], color="ink", width=1.5)
    c.arrow((2.15, 0.75), (2.15, 1.4), color="ink", width=1.5)
    words(c, 6.8, 0.4, "the next round")
