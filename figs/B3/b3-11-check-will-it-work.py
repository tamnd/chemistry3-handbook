"""B3, Chapter 11, fig:gtl-check-work. Four texts for a bacterium: with and without its promoter, its start sign and introns. Invented for this page."""

from _b3 import DNA, GREY, note, page, tint
from _b3_01 import words
from _b3_11 import GUEST, block
from chb.figlib import FULL, figure

START, OWN = "#0F6868", "#7C3AED"


def sign(c, x, y, w, text, ink):
    c.rounded_rect(x, y - 0.29, x + w, y + 0.29, 0.1, fill=tint(ink, 0.78), color=ink, width=1.0)
    words(c, x + w / 2, y, text)


def row(c, k, own, start, introns):
    y = 5.15 - 1.12 * k
    words(c, 0.2, y, str(k + 1), "right")
    c.segment((0.7, y), (13.2, y), color=DNA, width=1.6)
    if own:
        sign(c, 0.95, y, 2.9, "human promoter", OWN)
    else:
        sign(c, 0.95, y, 2.9, "bacterial promoter", START)
    if start:
        sign(c, 4.1, y, 0.9, "start", START)
    x = 5.3
    if introns:
        for w, coding in ((1.0, True), (1.4, False), (1.9, True), (1.5, False), (1.6, True)):
            block(c, x, x + w, y - 0.29, y + 0.29, tint(GUEST, 0.5) if coding else "#FFFFFF", GUEST if coding else GREY, 1.0)
            if not coding:
                words(c, x + w / 2, y, "intron", colour="mutedtext")
            x += w
    else:
        block(c, x, x + 4.5, y - 0.29, y + 0.29, tint(GUEST, 0.5), GUEST, 1.0)


@figure("b3-11-check-will-it-work", size=(FULL, 2.35), aspect="auto", kind="story",
        alt="Four lines of DNA. 1: bacterial promoter, start sign, gene with two introns. 2: human promoter, no start sign, gene with two introns. 3: bacterial promoter, start sign, gene without introns. 4: bacterial promoter, no start sign, gene without introns.")
def four(c):
    page(c, FULL, 2.35)
    for k, (own, start, introns) in enumerate(((False, True, True), (True, False, True), (False, True, False), (False, False, False))):
        row(c, k, own, start, introns)
    words(c, 0.7, 0.75, "start: the short word that a bacterial ribosome looks for", "right", "mutedtext")
    note(c, 13.3, 0.25)
