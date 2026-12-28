"""B3, Chapter 13, fig:sqc-ladder. The ladder of the 18 letters after the right primer. The moving figure is interactive/ladder-to-text."""

from _b3 import GREY
from _b3_01 import lines, words
from _b3_12 import page
from _b3_13 import NEW, ladder, tiles
from chb.figlib import FULL, figure


@figure("b3-13-ladder-to-text", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A film with four lanes, G, A, T and C, and 18 dark stripes. The gaps between them get smaller towards the top. Beside each stripe stands its letter. From the bottom to the top they are T, G, T, G, C, G, G, C, T, C, A, C, A, C, C, T, G, G. On the right the same text lies as a row of tiles from 5 prime to 3 prime.")
def ladder_to_text(c):
    page(c, FULL, 3.4)
    text = NEW[:18]
    ys = ladder(c, 0.5, 0.4, text, 7.0, 1.0, side=True, bend=0.028)
    c.arrow((5.45, ys[0]), (5.45, ys[-1]), color="ink", width=1.4)
    words(c, 5.65, ys[0], "short chains", "right", "mutedtext")
    words(c, 5.65, ys[-1], "long chains", "right", "mutedtext")
    lines(c, 6.1, 5.6, ["Read from the bottom to the top,", "and write from the left to the right."], "right")
    tiles(c, 6.35, 4.0, text, 0.37)
    c.text((6.3, 4.0), r"$5^\prime$", pos="left", gap=2)
    c.text((6.35 + 18 * 0.37, 4.0), r"$3^\prime$", pos="right", gap=2)
    words(c, 6.1, 2.6, "the gene of insulin after the right primer", "right", GREY)
