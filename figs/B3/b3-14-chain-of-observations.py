"""B3, Chapter 14, fig:cpr-chain. Six steps from 1987 to 2020, on a line that is true to scale."""

from _b3 import EDGE, GREY, PROTEIN, page
from _b3_01 import lines, panel, words
from chb.figlib import FULL, figure

STEPS = ((1987, ("five equal pieces", "behind a gene")), (1993, ("the same pattern", "in an archaeon")), (2005, ("the texts between", "are those of phages")),
         (2007, ("a piece in or out", "changes the safety")), (2012, ("a protein with an", "RNA cuts DNA")), (2020, ("a Nobel Prize for", "a tool")))


@figure("b3-14-chain-of-observations", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="A line of time from 1985 to 2022 with six boxes. 1987: five equal pieces behind a gene. 1993: the same pattern in an archaeon. 2005: the texts between are those of phages. 2007: a piece in or out changes the safety. 2012: a protein with an RNA cuts DNA. 2020: a Nobel Prize for a tool.")
def chain(c):
    page(c, FULL, 2.2)
    y = 2.75
    def at(t):
        return 0.5 + (t - 1985) * 12.6 / 37
    c.arrow((0.2, y), (13.4, y), color=EDGE, width=1.2)
    places = ((1.75, 1), (3.55, -1), (6.55, 1), (8.1, -1), (10.15, 1), (11.72, -1))
    for (year, text), (x, d) in zip(STEPS, places, strict=True):
        ink = GREY if year < 2005 else PROTEIN
        c.segment((at(year), y), (x, y + d * 0.75), color=ink, width=0.9)
        c.circle((at(year), y), 0.1, fill=ink, color=ink, width=0.6)
        low, high = (y + 0.75, y + 2.45) if d > 0 else (y - 2.45, y - 0.75)
        panel(c, x - 1.6, low, x + 1.6, high, ink, 0.93)
        words(c, x, high - 0.35, str(year), colour=ink)
        lines(c, x, high - 0.87, text)
