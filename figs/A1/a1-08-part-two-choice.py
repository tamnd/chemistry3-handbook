"""A1, Chapter 8, fig:rdx-choice. Four questions in order, and what one counts after a yes."""

from _a1_08 import ANALYTE, INDICATOR, PRODUCT, STRUT, TITRANT, page
from _a1_ideas import GREY, box, link

from chb.figlib import FULL, figure

H = 3.3
QUESTIONS = ((("Does it give or take", "a proton?"), ("protons", "acid and base"), ANALYTE), (("Is it a metal ion", "that a claw holds?"), ("claws", "complexes"), INDICATOR),
             (("Does it give or take", "electrons fast?"), ("electrons", "redox"), TITRANT), (("Does it fall out", "as a pure solid?"), ("mass", "weigh the solid"), PRODUCT))


@figure("a1-08-part-two-choice", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four questions, one under the other. A proton to give or take: count protons. A metal ion that a claw holds: count claws. Electrons to give or take fast: "
            "count electrons. A pure solid that falls out: weigh it. After four times no: separate first, or measure light.")
def choice(c):
    page(c, FULL, H)
    last = None
    for k, (ask, answer, colour) in enumerate(QUESTIONS):
        y = 7.65 - 1.72 * k
        q = box(c, 3.6, y, 4.6, 1.12, ask, colour=GREY)
        a = box(c, 10.6, y, 4.0, 1.12, answer, colour=colour, strong=True)
        link(c, q, a, STRUT + "yes")
        if last:
            link(c, last, q, STRUT + "no", side=1)
        last = q
    end = box(c, 6.73, 0.62, 8.6, 0.72, "separate it first, or measure light", colour=GREY)
    link(c, last, (3.6, end[1], end[2], end[3]), STRUT + "no", side=1)
