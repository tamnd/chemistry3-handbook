"""B3, Chapter 14, fig:cpr-fact-or-value. Three mixed sentences, each taken apart into a question of fact and a question of value."""

from _b3 import GREY, RIGHT, page, tint
from _b3_01 import lines, words
from chb.figlib import FULL, figure

VIOLET = "#6D28D9"
ROWS = ((("It is safe", "enough."), ("How often does a cut", "stand at a wrong place?"), ("How many wrong cuts", "are too many?")),
        (("It helps the", "patient."), ("How many of a hundred", "are well after ten years?"), ("Is this gain worth the", "pain and the money?")),
        (("People want", "it."), ("How many say yes", "when one asks them?"), ("Whose yes counts, and", "who speaks for the unborn?")))


@figure("b3-14-fact-or-value", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A sheet with three rows. Each row has a sentence, a question of fact and a question of value. It is safe enough: how often does a cut stand at a wrong place, and how many wrong cuts are too many. It helps the patient: how many of a hundred are well after ten years, and is this gain worth the pain and the money. People want it: how many say yes when one asks them, and whose yes counts, and who speaks for the unborn.")
def fact_or_value(c):
    page(c, FULL, 2.5)
    x = (0.1, 3.35, 8.35, 13.35)
    words(c, 1.7, 6.0, "somebody says", colour=GREY)
    words(c, 5.85, 6.0, "fact: count or measure", colour=RIGHT)
    words(c, 10.85, 6.0, "value: talk and decide", colour=VIOLET)
    for k, row in enumerate(ROWS):
        y1 = 5.65 - 1.85 * k
        y0 = y1 - 1.65
        for j, ink in enumerate((GREY, RIGHT, VIOLET)):
            c.rounded_rect(x[j], y0, x[j + 1] - 0.18, y1, 0.12, fill=tint(ink, 0.93), color=ink, width=0.9)
            lines(c, (x[j] + x[j + 1] - 0.18) / 2, (y0 + y1) / 2 + 0.21, row[j], colour="ink")
