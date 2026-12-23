"""A1, Chapter 1, fig:qst-look-here. The strip of the seven verbs with the two of this chapter in colour."""

from _a1 import page, strip
from _a1_01 import STRUT, W

from chb.figlib import FULL, figure


@figure("a1-01-look-here-first", size=(FULL, 0.9), aspect="auto", kind="drawing",
        alt="A strip of seven arrows: ask, sample, prepare, separate, measure, compare, tell. The first two are in colour. Under them stands: this chapter.")
def look(c):
    page(c, FULL, 0.9)
    at = strip(c, 0.1, W - 0.35, 1.6, lit=("ask", "sample"), h=0.8)
    c.brace((at["sample"] + 0.85, 1.07), (at["ask"] - 0.95, 1.07), color="muted")
    c.text(((at["ask"] + at["sample"]) / 2, 0.55), STRUT + "this chapter")
