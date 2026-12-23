"""E1, Chapter 4, fig:sun-lab-page. The page of the data lab: a table for five texts, and empty axes for the graph."""

from _e1_04 import lines, page, quad, say

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = (("Faurschou 2007", "20", "4", "0.5 1 2 4"), ("Kim 2010", "", "", ""), ("Teramura 2012", "", "", ""), ("Bimczok 2007", "", "", ""), ("EU text 2006", "none", "", ""))


@figure("e1-04-lab-half-page", size=(FULL, 3.0), kind="drawing",
        alt="A page for the data lab. On the left a table with the columns text, people, number on the label and amounts, with the line for Faurschou 2007 filled in and four lines to fill in. On the right "
            "empty axes: the number of the film from 0 to 30 against 0 to 2 milligrams on a square centimetre.")
def lab(c):
    page(c, FULL, 3.0)
    top, row, right = 6.9, 0.78, 7.6
    quad(c, 0, top - 0.8, right, top, fill="#F3F4F6")
    for x, name in ((0.0, "text"), (2.75, "people"), (4.05, "label"), (5.25, "amounts")):
        say(c, x + 0.12, top - 0.4, name, pos="right")
        c.segment((x, top), (x, top - 0.8 - 5 * row), color="muted", width=0.6)
        for k, r in enumerate(ROWS):
            v = r[{"text": 0, "people": 1, "label": 2, "amounts": 3}[name]]
            if v:
                say(c, x + 0.12, top - 0.8 - (k + 0.5) * row, v, "accent" if name != "text" else "ink", "right")
    c.segment((right, top), (right, top - 0.8 - 5 * row), color="muted", width=0.6)
    for y in (top, *(top - 0.8 - row * k for k in range(6))):
        c.segment((0, y), (right, y), color="muted", width=0.6)
    say(c, 0.0, 1.55, "One sentence that all five allow:", pos="right")
    for y in (0.95, 0.35):
        c.segment((0, y), (right, y), color="muted", width=0.6)
    f = ph.Frame(c, (0, 2.1), (0, 32), box=(8.7, 1.0, 13.3, 6.2))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 5, 10, 15, 20, 25, 30))
    c.circle(f(2, 30), 0.11, color="ink", width=1.0, fill="ink")
    say(c, 11.0, 0.25, "mg on a square centimetre")
    lines(c, 8.0, 6.75, ("number of the film",), pos="right")
