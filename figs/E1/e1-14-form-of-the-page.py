"""E1, Chapter 14, fig:day-form. The page with its eight fields, two of them dark."""

from _e1 import page
from _e1_14 import box, say

from chb.figlib import WIDE, figure

DARK = "#1E3A5F"


@figure("e1-14-form-of-the-page", size=(WIDE, 3.0), kind="drawing",
        alt="A page with eight fields. In the first row the thing, in the second and third row, dark, the question and the danger. Then the method, the table "
            "beside the picture, the sentence, and the sources.")
def form(c):
    page(c, WIDE, 3.0)
    box(c, 0.9, 0.15, 9.9, 7.45, width=1.2)
    fields = ((1, "Thing", "what, and where from", 1.1, 6.55, 9.7, 7.25), (2, "Question", "substance, unit, sample, time", 1.1, 5.7, 9.7, 6.4),
              (3, "Danger", "which of the six signs?", 1.1, 4.85, 9.7, 5.55), (4, "Method", "what you did, with amounts", 1.1, 4.0, 9.7, 4.7),
              (5, "Table", "", 1.1, 2.0, 5.3, 3.85), (6, "Picture", "", 5.5, 2.0, 9.7, 3.85),
              (7, "Sentence", "number, doubt, unit, day", 1.1, 1.15, 9.7, 1.85), (8, "Sources", "which numbers are not yours", 1.1, 0.3, 9.7, 1.0))
    for n, name, words, x0, y0, x1, y1 in fields:
        dark = n in (2, 3)
        box(c, x0, y0, x1, y1, fill=DARK if dark else "#EEF3FB", width=0.7)
        say(c, x0 + 0.2, y1 - 0.35, f"{n}  {name}", "white" if dark else "ink", pos="right")
        if words:
            say(c, x0 + 3.0, y1 - 0.35, words, "white" if dark else "muted", pos="right")
    for k in range(4):
        c.segment((1.4, 2.2 + 0.32 * k), (5.0, 2.2 + 0.32 * k), color="muted", width=0.6)
    for x in (1.4, 2.6, 3.8, 5.0):
        c.segment((x, 2.2), (x, 3.16), color="muted", width=0.6)
    c.path([(7.0, 3.3), (7.15, 2.25), (8.15, 2.25), (8.3, 3.3)], color="ink", width=1.0)
    c.segment((7.07, 2.8), (8.23, 2.8), color="#0284C7", width=1.0)
