"""B3, Chapter 8, fig:cdn-check-read. Check question: a message of three words and four blocks of the square. Invented for this page."""

from _b3 import page
from _b3_01 import words
from _b3_08 import block, word_strip
from _b3_strand import end
from chb.figlib import FULL, figure


@figure("b3-08-check-read-three-words", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A message from 5 prime to 3 prime: GAU CUG AAA, with a frame under each word and an empty bead below. At the right four blocks of the square: words that begin with GA, CU, AA and UA.")
def check_read(c):
    page(c, FULL, 1.95)
    end(c, 0.65, 3.4, "5", "left")
    mids = word_strip(c, 0.75, 3.4, "GAUCUGAAA", w=0.48, h=0.55)
    end(c, 5.15, 3.4, "3", "right")
    for m in mids:
        c.arrow((m, 2.75), (m, 2.15), color="ink", width=1.0)
        c.circle((m, 1.75), 0.33, fill="white", color="#6B7280", width=1.2)
        words(c, m, 1.75, "?")
    for k, two in enumerate(("GA", "CU", "AA", "UA")):
        block(c, 6.0 + 1.86 * k, 4.0, two, w=1.76, line=0.55)
