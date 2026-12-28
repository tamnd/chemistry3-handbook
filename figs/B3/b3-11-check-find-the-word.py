"""B3, Chapter 11, fig:gtl-check-find. Three double strands of which only the upper one has its letters. P and R do not read the same on the other strand, and Q does."""

from _b3 import note, page
from _b3_01 import words
from _b3_strand import APART, FOOT, SHORT, end, partner, phosphate, strand, sugar
from chb.figlib import FULL, figure

ROWS = (("P", "GAATTG", 0.9, 4.25), ("Q", "GATATC", 7.6, 4.25), ("R", "GATTAG", 0.9, 1.1))
if [w == partner(w)[::-1] for _, w, _, _ in ROWS] != [False, True, False]:
    raise ValueError("the answer has changed")


@figure("b3-11-check-find-the-word", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three double strands of six pairs, each with its upper strand from 5 prime to 3 prime: P is GAATTG, Q is GATATC, R is GATTAG. In the lower strands the letters are empty white fields.")
def find(c):
    page(c, FULL, 2.7)
    pitch = 0.8
    for name, word, x, y in ROWS:
        words(c, x - 0.75, y + APART + 0.6, rf"\textbf{{{name}}}", "right")
        strand(c, x + 0.3, y + APART, word, False, "left", pitch, ends=False)
        end(c, x + 0.3 - 0.52, y + APART, "5", "left")
        end(c, x + 0.3 + 5 * pitch + 0.16, y + APART, "3", "right")
        c.segment((x + 0.3, y), (x + 0.3 + 5.5 * pitch, y), color="#475569", width=1.3)
        for k in range(len(word)):
            m = x + 0.3 + k * pitch
            top = y + FOOT + SHORT - 0.1
            c.polygon([(m - 0.25, y + FOOT), (m + 0.25, y + FOOT), (m + 0.25, top), (m - 0.25, top)], fill="white", color="#94A3B8", width=0.8)
            words(c, m, (y + FOOT + top) / 2, "?", colour="mutedtext")
            sugar(c, m, y)
            phosphate(c, m + pitch / 2, y)
        end(c, x + 0.3 - 0.16, y, "3", "left")
        end(c, x + 0.3 + 5.5 * pitch + 0.12, y, "5", "right")
    note(c, 13.35, 0.35)
