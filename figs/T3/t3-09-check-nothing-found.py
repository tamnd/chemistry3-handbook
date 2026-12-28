"""T3, Chapter 9, fig:dlt-check-nothing-found. A check question: two reports, each with zero signs found, but one rests on far more
tests. Which report lets a maker promise the smaller hidden harm? The reader ticks one and says why. A drawing."""

from _t3 import GREY, page, words
from _t3_09 import ASK
from chb.figlib import figure


def box(c, a, b, d, e):
    c.polygon([(a, d), (b, d), (b, e), (a, e)], fill=None, color=GREY, width=1.0)


def card(c, x, y, w, h, head, lines):
    box(c, x, x + w, y, y + h)
    words(c, x + w / 2, y + h - 0.5, head, colour=ASK, size="small")
    for k, t in enumerate(lines):
        words(c, x + w / 2, y + h - 1.2 - 0.5 * k, t, colour="ink")
    box(c, x + w / 2 - 0.22, x + w / 2 + 0.22, y + 0.45, y + 0.89)


@figure("t3-09-check-nothing-found", size=(5.3, 2.9), kind="drawing",
        alt="Two report cards side by side, each with an empty tick box. The left card reads zero of twenty tests found a sign. The "
            "right card reads zero of a hundred tests found a sign. The question above asks which report is the stronger one.")
def check(c):
    page(c, 5.3, 2.9)
    words(c, 6.7, 6.4, "which report is the stronger one?", colour="ink")
    card(c, 1.5, 1.2, 4.6, 4.3, "Report A", ["0 of 20 tests", "found a sign"])
    card(c, 7.3, 1.2, 4.6, 4.3, "Report B", ["0 of 100 tests", "found a sign"])
