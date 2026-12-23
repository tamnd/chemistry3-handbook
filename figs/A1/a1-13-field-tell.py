"""A1, Chapter 13, fig:ubg-field. The strip of the seven verbs with the last one in colour."""

from _a1_13 import STRUT, W, page, strip
from chb.figlib import FULL, figure


@figure("a1-13-field-tell", size=(FULL, 0.9), aspect="auto", kind="drawing",
        alt="A strip of seven arrows: ask, sample, prepare, separate, measure, compare, tell. The last one, tell, is in colour. Under it stands: this chapter and the next one.")
def field(c):
    page(c, FULL, 0.9)
    at = strip(c, 0.1, W - 0.35, 1.6, lit=("tell",), h=0.8)
    c.brace((at["tell"] + 0.85, 1.07), (at["tell"] - 0.95, 1.07), color="muted")
    c.text((W - 0.2, 0.55), STRUT + "this chapter and the next one", pos="left")
