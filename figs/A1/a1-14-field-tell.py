"""A1, Chapter 14, fig:qua-field. The strip of the seven verbs with the one of this chapter in colour, and the arrow back over the other six."""

from _a1 import STRUT, page, strip

from chb.figlib import FULL, figure

W = 13.46


@figure("a1-14-field-tell", size=(FULL, 0.95), aspect="auto", kind="drawing",
        alt="A strip of seven arrows: ask, sample, prepare, separate, measure, compare, tell. The last one, tell, is in colour, and an arrow goes from it back to the first one.")
def field(c):
    page(c, FULL, 0.95)
    at = strip(c, 0.1, W - 0.35, 1.7, lit=("tell",), h=0.8)
    c.path([(at["tell"], 1.22), (at["tell"], 0.7), (at["ask"], 0.7)], color="muted", width=1.0)
    c.arrow((at["ask"], 0.7), (at["ask"], 1.22), color="muted", width=1.0)
    c.text(((at["ask"] + at["tell"]) / 2, 0.35), STRUT + "does it still hold?", color="mutedtext")
