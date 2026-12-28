"""B3, Chapter 8, fig:cdn-filter. The filter of 1964: the ribosome stays on it, and with it the transfer RNA that fits the three letters."""

from _b3 import EDGE, GREY, page, tint
from _b3_01 import panel, words
from _b3_08 import carrier, word_strip
from chb.figlib import FULL, figure


def ribosome(c, x, y, s=1.0):
    """The two parts of a ribosome as two rounded bodies; the message lies between them at height y."""
    ink = "#64748B"
    c.rounded_rect(x - 1.5 * s, y - 1.05 * s, x + 1.5 * s, y - 0.3 * s, 0.3 * s, fill=tint(ink, 0.7), color=ink, width=1.1)


@figure("b3-08-triplet-holds-its-partner", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two panels with a filter as a dashed line. Left, no triplet: the ribosome stays on the filter and all transfer RNAs with their loads are below it. Right, with the triplet UUU: the transfer RNA with phenylalanine sits on the ribosome and stays above the filter; those with lysine and valine are below.")
def triplet(c):
    page(c, FULL, 3.0)
    for x0, title, held in ((0.1, "no triplet", False), (6.85, "with the triplet UUU", True)):
        panel(c, x0, 0.1, x0 + 6.5, 7.45, GREY)
        words(c, x0 + 0.2, 7.1, title, "right")
        c.segment((x0 + 0.1, 3.1), (x0 + 6.4, 3.1), color=EDGE, width=3.0, dash="dashed")
        words(c, x0 + 6.35, 2.8, "filter", "left")
        ribosome(c, x0 + 3.2, 4.3, 1.0)
        words(c, x0 + 3.2, 3.62, "ribosome")
        if not held:
            words(c, x0 + 3.2, 5.6, "nothing stays on it")
        if held:
            word_strip(c, x0 + 3.2 - 0.63, 4.27, "UUU", w=0.42, h=0.46, frames=False)
            carrier(c, x0 + 3.2, 4.98, "AAG", "F", s=0.85)
        low = [("UUU", "K"), ("CAA", "V")] + ([] if held else [("AAG", "F")])
        for k, (w, a) in enumerate(low):
            carrier(c, x0 + 0.7 + 1.93 * k, 0.85, w, a, s=0.48)
