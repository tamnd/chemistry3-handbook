"""E1, Chapter 14, fig:day-summary. Thing, question, number and doubt, and the way back from a second person."""

from _e1 import page
from _e1_ideas import box, link

from chb.figlib import FULL, figure


@figure("e1-14-summary-thing-question-number", size=(FULL, 1.75), kind="map",
        alt="Four boxes in a row with arrows: the thing, an orange; the question, how many mg in 100 mL; the number, 46 mg; the doubt, plus or minus 2. From the last one an arrow goes down to a second person who "
            "repeats it, and from there back to the question.")
def summary(c):
    page(c, FULL, 1.75)
    y = 3.4
    a = box(c, 1.35, y, 2.4, 1.3, ["thing", "one orange"], "#E8862E", strong=True)
    b = box(c, 5.0, y, 3.0, 1.3, ["question", "mg in 100 mL?"], "#1D4ED8", strong=True)
    d = box(c, 8.65, y, 2.4, 1.3, ["number", "46 mg"], "#0F6868", strong=True)
    e = box(c, 12.05, y, 2.4, 1.3, ["doubt", "± 2 mg"], "#BE123C", strong=True)
    link(c, a, b)
    link(c, b, d)
    link(c, d, e)
    f = box(c, 8.65, 0.75, 4.6, 0.85, "somebody else does it again", "#6B7280")
    link(c, e, f)
    link(c, f, b)
