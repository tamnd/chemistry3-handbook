"""T3, Chapter 11, fig:fpr-card. The card of a reader: six lines, each with its question."""

from _t3 import GREY, box, page, words

from chb.figlib import figure

LINES = (("1. unit", "Which job, how much of it, for how long?"), ("2. line", "What is inside, and what did they leave out?"),
         ("3. sharing", "Who carries what is shared, and by which rule?"), ("4. data", "Who measured, and how wide are the hills?"),
         ("5. year", "How old is the table, and for which place?"), ("6. sponsor", "Who asked, who paid, and what is missing?"))


@figure("t3-11-six-lines-on-a-report", size=(5.3, 3.4), kind="drawing",
        alt="A card with six lines. Unit: which job, how much of it, for how long? Line: what is inside, and what did they leave out? Sharing: who carries what is shared, and by which rule? Data: who measured, and how wide are the hills? Year: how old is the table, and for which place? Sponsor: who asked, who paid, and what is missing?")
def fig(c):
    page(c, 5.3, 3.4)
    c.rounded_rect(0.3, 0.3, 13.1, 8.3, 0.25, color=GREY, width=1.4)
    for k, (a, b) in enumerate(LINES):
        y = 7.5 - 1.28 * k
        box(c, 2.1, y, 2.8, 0.85, a, strong=True)
        words(c, 3.9, y + 0.05, b, pos="right")
        c.segment((3.9, y - 0.42), (12.7, y - 0.42), color=GREY, width=0.6, dash="dotted")
