"""A1, Chapter 3, fig:std-field. The strip of the seven verbs with the one of this chapter in colour."""

from _a1 import STRUT, page, strip

from chb.figlib import FULL, figure

W = 13.46


@figure("a1-03-field-compare", size=(FULL, 0.9), aspect="auto", kind="drawing",
        alt="A strip of seven arrows: ask, sample, prepare, separate, measure, compare, tell. The sixth one, compare, is in colour. Under it stands: this chapter.")
def field(c):
    page(c, FULL, 0.9)
    at = strip(c, 0.1, W - 0.35, 1.6, lit=("compare",), h=0.8)
    c.brace((at["compare"] + 0.85, 1.07), (at["compare"] - 0.95, 1.07), color="muted")
    c.text((at["compare"], 0.55), STRUT + "this chapter")
