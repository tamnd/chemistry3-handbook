"""B3, Chapter 8, fig:cdn-error. The wrong idea, an amino acid that sits on its word, and what is there. A drawing, not to scale."""

from _b3 import RIGHT, cross, hook, page
from _b3_01 import lines, words
from _b3_08 import bead, carrier, word_strip
from chb.figlib import FULL, figure


@figure("b3-08-error-key-and-lock", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Left, crossed out: a message with the word UUU in a hollow, and phenylalanine sits in the hollow like a key in a lock. Right: a transfer RNA holds the word with the three letters AAG, and phenylalanine hangs at the other end, far away from the message.")
def key_and_lock(c):
    page(c, FULL, 2.35)
    word_strip(c, 0.5, 1.5, "GCAUUUGGC", w=0.5, h=0.55, frames=False)
    c.path([(2.0, 1.82), (2.0, 2.35), (2.3, 2.75), (2.95, 2.75), (3.5, 2.35), (3.5, 1.82)], color="#6B7280", width=1.6)
    bead(c, 2.75, 2.2, "F", r=0.34)
    cross(c, 5.3, 4.6, 0.3)
    words(c, 0.5, 4.6, "a key in its lock", "right")
    c.segment((6.3, 0.4), (6.3, 5.6), color="#D5D9DE", width=0.8)
    word_strip(c, 7.0, 1.1, "GCAUUUGGC", w=0.5, h=0.55, frames=False)
    out = carrier(c, 9.25, 1.86, "AAG", "F", s=1.05)
    lines(c, 7.0, 4.6, ("a carrier with", "two ends"), "right")
    words(c, out[0] + 0.45, out[1], "7 nm away", "right", "mutedtext")
    hook(c, 13.0, 5.2, 0.24)
    words(c, 11.75, 1.95, "only letters touch", "center", RIGHT)
