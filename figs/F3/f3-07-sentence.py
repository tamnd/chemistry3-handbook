"""F3, Chapter 7, fig:rep-sentence. A result in one sentence and the five parts of it."""

from _f3_07 import GOOD, MEAN, RANGE, READ, SPREAD, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PARTS = [("The nitrogen from nitric oxide that filled the globe", "what was measured", READ),
         ("weighed 2.3001 g;", "the value and its unit", MEAN),
         ("the standard uncertainty", "the kind of doubt", SPREAD),
         ("is 0.0009 g,", "the doubt and its unit", RANGE),
         ("from the scatter of four fillings.", "where the doubt comes from", GOOD)]


@figure("f3-07-sentence", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="The sentence from the text cut into five coloured strips, one under the other. Beside each strip stands its task: what was "
            "measured, the value and its unit, the kind of doubt, the doubt and its unit, and where the doubt comes from.")
def sentence(c):
    f = ph.Frame(c, (0, 12), (0, 5.5))
    for i, (words, task, colour) in enumerate(PARTS):
        y = 5.0 - 1.08 * i
        c.polygon([f(0, y - 0.42), f(7.1, y - 0.42), f(7.1, y + 0.42), f(0, y + 0.42)], fill=tint(colour, 0.85), color=colour, width=0.7)
        c.text(f(0.15, y), words, pos="right", gap=0)
        c.segment(tuple(f(7.1, y)), tuple(f(7.6, y)), color=colour, width=0.9)
        c.text(f(7.7, y), task, pos="right", gap=0, color=colour)
