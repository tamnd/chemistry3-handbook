"""B3, Chapter 6, fig:trx-opening. A line of letters without a gap and a machine that cannot see where a book begins. The letters are the first 72 of the problem page, invented."""

from _b3 import page, tint
from _b3_01 import words
from _b3_06 import MACHINE, SEARCH, polymerase
from chb.figlib import FULL, figure


@figure("b3-06-opening-books-without-gaps", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Above, a long row of grey books that stand back to back, all without a title. Below, one line of letters that runs out of the picture on both sides. A machine with a question mark sits on the line.")
def opening(c):
    page(c, FULL, 2.0)
    for k in range(52):
        x, h = 0.15 + 0.256 * k, 1.35 + 0.12 * ((k * 7) % 5) / 4
        c.rounded_rect(x, 3.1, x + 0.235, 3.1 + h, 0.03, fill=tint("#6B7280", 0.72 + 0.05 * (k % 3)), color="#6B7280", width=0.7)
    c.segment((0.0, 3.08), (13.59, 3.08), color="#4B5563", width=2.0)
    words(c, 6.8, 2.7, "four thousand books, one long shelf, no titles")
    polymerase(c, 7.6, 1.15, 2.6, 1.5, 0.8)
    for k, a in enumerate(SEARCH[:62]):
        c.text((0.0 + 0.223 * k, 1.0), r"\strut " + a, gap=0, size="scriptsize")
    words(c, 7.6, 1.55, "?", colour=MACHINE)
    words(c, 7.6, 0.2, "Where does a book begin?")
