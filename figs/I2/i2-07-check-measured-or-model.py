"""I2, Chapter 7, fig:hmp-check-model. Four sentences to sort: measured, or from a model."""

from _i2_07 import METAL, page, say, table
from chb.figlib import FULL, figure


@figure("i2-07-check-measured-or-model", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A table to fill in with four sentences. A: in copper sulfate two oxygen stand at 236 pm. B: the single electron of copper sits in the place that aims at the four near ones. C: in manganese fluoride the six distances differ by less than 3 "
            "pm. D: a stretch of 12 percent brings copper 0.9 gaps. Two empty columns: measured, from a model.")
def check_measured_or_model(c):
    page(c, FULL, 2.75)
    xs = (0.2, 10.6, 12.5)
    y = table(c, xs, 6.5, ("the sentence", "measured", "model"), [[""] * 3] * 4, step=1.3)
    for k, words in enumerate(("In copper sulfate two oxygen stand at 236 pm.", "The single electron of copper aims at the four near ones.", "In manganese fluoride the six distances differ by less than 3 pm.",
                               "A stretch of 12 percent gains 0.9 gaps for copper.")):
        at = y + 1.3 * (3.5 - k)
        say(c, 0.2, at, "ABCD"[k], pos="right", bold=True)
        say(c, 0.7, at, words, pos="right", small=True)
        for x in xs[1:]:
            c.rounded_rect(x - 0.27, at - 0.27, x + 0.27, at + 0.27, 0.05, color=METAL, width=1.1, fill="white")
