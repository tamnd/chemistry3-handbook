"""A1, Chapter 14, fig:qua-one-page. The plan of a whole analysis on one page, for nitrate in a well. The case is invented."""

from _a1 import VERBS
from _a1_14 import ANALYTE, GREY, RIGHT, TITRANT, page, paper, tint, words

from chb.figlib import FULL, figure

ROWS = (("Is there less than 50 mg/L in the well?", "the family says what it will do with it"),
        ("one bottle after five minutes of flow, 4 May", "a second bottle, taken an hour later"),
        ("filter it, and keep it cold and dark", "clean water goes through the same filter"),
        ("not needed: the colour comes from nitrate", "a known amount added comes back"),
        ("a colour, read with light", "a control sample of 40 mg/L and a blank"),
        ("a line from five standards, 0 to 60 mg/L", "a standard from another bottle"),
        ("value, range, and the word for the family", "a colleague reads it and says it back"))


@figure("a1-14-seven-verbs-one-page", size=(FULL, 3.35), aspect="auto", kind="diagram",
        alt="A sheet with seven rows, one for each verb, and two columns: what we do, and how we know that it worked. For example: measure, a colour read with light; a control sample of 40 milligram in a litre and a blank go along.")
def plan(c):
    page(c, FULL, 3.35)
    paper(c, 0.1, 0.1, 13.2, 8.3, fold=0.45, fill="#FFFEFA")
    words(c, (2.2, 7.85), r"\textbf{what we do}", pos="right")
    words(c, (7.75, 7.85), r"\textbf{how we know that it worked}", pos="right", colour=RIGHT)
    c.polygon([(7.6, 0.25), (13.15, 0.25), (13.15, 7.5), (7.6, 7.5)], fill=tint(RIGHT, 0.93), color=None)
    for k, (verb, (do, know)) in enumerate(zip(VERBS, ROWS, strict=True)):
        y = 7.0 - 1.02 * k
        c.segment((0.25, y + 0.5), (13.15, y + 0.5), color="light", width=0.8)
        c.polygon([(0.3, y - 0.3), (1.75, y - 0.3), (1.95, y), (1.75, y + 0.3), (0.3, y + 0.3), (0.5, y)], fill=tint(ANALYTE, 0.85), color=ANALYTE, width=0.8)
        words(c, (1.13, y), verb, colour=ANALYTE)
        words(c, (2.2, y), do, pos="right")
        words(c, (7.75, y), know, pos="right")
