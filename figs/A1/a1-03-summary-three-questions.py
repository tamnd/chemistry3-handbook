"""A1, Chapter 3, fig:std-summary. Three questions to a bottle, a label that has no answer and a label that has all."""

from _a1_03 import BASE, RIGHT, STRUT, WRONG, bottle, page

from chb.figlib import FULL, figure

ROWS = (("against what?", "nothing", "phthalate"), ("when?", "nothing", "3 March"), ("how sure?", "nothing", "0.0001 mol/L"))


@figure("a1-03-summary-three-questions", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Left a bottle with the label sodium hydroxide, 0.1000 mol/L. Right a bottle with the label 0.1006 mol/L. Between them three questions: against what, when, how sure. "
            "The left bottle says nothing to all three. The right one says phthalate, 3 March, 0.0001 mol/L.")
def three(c):
    page(c, FULL, 2.1)
    bottle(c, 1.6, 0.25, 2.8, 4.7, words=("sodium", "hydroxide", "0.1000 mol/L"), fill="#F6E7D3")
    bottle(c, 11.85, 0.25, 2.8, 4.7, words=("sodium", "hydroxide", "0.1006 mol/L"), fill="#F6E7D3")
    for k, (q, no, ans) in enumerate(ROWS):
        y = 3.75 - 1.25 * k
        c.rounded_rect(5.35, y - 0.36, 7.95, y + 0.36, 0.1, fill="#FBF4EC", color=BASE, width=1.0)
        c.text((6.65, y), STRUT + q)
        c.segment((5.3, y), (4.85, y), color="muted", width=0.9)
        c.text((4.75, y), STRUT + no, pos="left", color=WRONG)
        c.segment((8.0, y), (8.2, y), color="muted", width=0.9)
        c.text((8.2, y), STRUT + ans, pos="right", color=RIGHT)
