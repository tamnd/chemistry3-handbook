"""F6, Chapter 10, fig:dye-answer. Questions 3573 to 3575 of the minutes of 21 July 1860, shortened."""

from _f6_10 import FULL, SOURCE, figure, page, paper

LINES = [r"\textbf{3573.} \textit{Is that cultivation the result of free agency on the part of the ryots?}",
         "``it is in no instance the result of free agency,", "but ... it is always compulsory.''", None,
         r"\textbf{3574.} \textit{Which facts have induced you to hold this belief?}",
         "``First, I believe it to be unprofitable''; and six more.", None,
         r"\textbf{3575.} \textit{Can you point to any records regarding acts of violence?}",
         "``an abstract of forty-nine serious cases'', 1830 to 1859"]


@figure("f6-10-the-answer-of-1860", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="A typed page with three questions and answers. 3573, is the cultivation the result of free agency: in no instance, it is always compulsory. 3574, which facts: first, I believe it to be unprofitable, and six more. 3575, records of "
            "acts of violence: an abstract of forty-nine serious cases, 1830 to 1859.")
def answer(c):
    page(c, FULL, 2.45)
    paper(c, 0.2, 0.1, 13.2, 6.1, LINES, "Ashley Eden before the Indigo Commission, 21 July 1860, minutes, page 2",
          marks=((2, SOURCE), (3, SOURCE), (6, SOURCE), (9, SOURCE)), lead=0.51, size="small")
