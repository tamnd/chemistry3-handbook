"""A1, Chapter 11, fig:cal-summary. Four questions, and the ruler that each answer asks for."""

from _a1_11 import ANALYTE, GREY, STRUT, page
from _a1_ideas import box, link

from chb.figlib import FULL, figure

ASK = (("Do the residuals", "show a pattern?", "yes", ("a curve, a shorter", "range, or weights")),
       ("Does the matrix", "add a signal?", "yes", ("take off a blank", "of the matrix")),
       ("Does the matrix", "turn the line?", "yes", ("standards in the matrix", "or standard additions")),
       ("Is a part lost, and", "never the same part?", "yes", ("an internal", "standard")))


@figure("a1-11-summary-choose-a-ruler", size=(FULL, 3.05), aspect="auto", kind="drawing",
        alt="Four questions from left to right, joined by arrows with the word no. Do the residuals show a pattern: a curve, a shorter range, or weights. Does the matrix add a signal: take off a blank of the matrix. Does the "
            "matrix turn the line: standards in the matrix or standard additions. Is a part lost, and never the same part: an internal standard. Four times no: the line in water is good.")
def ruler(c):
    page(c, FULL, 3.05)
    last = None
    for k, (one, two, _, ways) in enumerate(ASK):
        y = 6.75 - 1.5 * k
        q = box(c, 2.6, y, 4.3, 1.0, [one, two], colour=GREY)
        a = box(c, 10.4, y, 5.2, 1.0, list(ways), colour=ANALYTE, strong=True)
        link(c, q, a, STRUT + "yes")
        if last:
            link(c, last, q, STRUT + "no", side=1)
        last = q
    end = box(c, 2.6, 0.75, 4.3, 0.7, "the line in water is good", colour=ANALYTE, strong=True)
    link(c, last, end, STRUT + "no", side=1)
