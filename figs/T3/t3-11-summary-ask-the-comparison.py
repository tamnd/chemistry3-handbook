"""T3, Chapter 11, fig:fpr-summary. Five doors of a comparison and the sentence at the end."""

from _t3 import box, page, words

from chb.figlib import figure

ROWS = (("1. job", "Do both do the same job, in full?"), ("2. uses", "Where do the lines cross, and will it live so long?"), ("3. sharing", "Who carries what is shared? Try a second rule."),
        ("4. spread", "In how many of 100 draws does the loser win?"), ("5. sponsor", "Who asked, and which row is missing?"))


@figure("t3-11-summary-ask-the-comparison", size=(5.3, 3.5), kind="drawing",
        alt="Five rows, each with a word and a question. Job: do both do the same job, in full? Uses: where do the lines cross, and will it live so long? Sharing: who carries what is shared? Try a second rule. Spread: in how many of 100 draws does the loser win? Sponsor: who asked, and which row is missing? Below them the sentence: for this job, after so many uses, with this rule, A counts less than B, in so many of 100 draws.")
def fig(c):
    page(c, 5.3, 3.5)
    for k, (a, b) in enumerate(ROWS):
        y = 8.2 - 1.3 * k
        box(c, 1.9, y, 3.0, 0.9, a, strong=True)
        box(c, 8.3, y, 9.4, 0.9, b)
        if k:
            c.arrow((1.9, y + 0.8), (1.9, y + 0.48), width=0.9)
    words(c, 6.73, 1.4, ["For this job, after so many uses and with this rule for sharing,", "A counts less than B in so many of 100 draws."])
