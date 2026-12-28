"""B3, Chapter 8, fig:cdn-check-load. Check question: three loaded transfer RNAs, one of them with a wrong load, and a message. Invented for this page."""

from _b3 import page
from _b3_01 import words
from _b3_08 import carrier, word_strip
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-08-check-wrong-load", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three transfer RNAs with their words below, read from left to right as 3 prime to 5 prime: AAG with phenylalanine, CAA with isoleucine, UUU with lysine. At the right the message GUU AAA UUC with three empty beads.")
def wrong_load(c):
    page(c, FULL, 2.5)
    for k, (w, a) in enumerate((("AAG", "F"), ("CAA", "I"), ("UUU", "K"))):
        x = 1.0 + 2.5 * k
        carrier(c, x, 2.6, w, a, s=0.66)
        words(c, x - 0.68, 2.35, "3\u2032", "left", "mutedtext")
        words(c, x + 0.68, 2.35, "5\u2032", "right", "mutedtext")
        words(c, x, 1.55, "ABC"[k])
    end(c, 9.2, 4.4, "5", "left")
    mid = word_strip(c, 9.3, 4.4, "GUUAAAUUC", w=0.43, h=0.52)
    c.segment((mid[0], 2.7), (mid[2], 2.7), color="#6B7280", width=1.2)
    for m in mid:
        c.circle((m, 2.7), 0.34, fill="white", color="#6B7280", width=1.2)
        words(c, m, 2.7, "?")
    words(c, 9.3, 5.3, "the message", "right")
