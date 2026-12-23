"""F3, Chapter 6, fig:prp-summary-map. From a budget to the uncertainty of the result, in five stops."""

from _f3_06 import MEAN, READ, SPREAD

from chb.figlib import FULL, figure, tint

STEP = 5.4
P = r"\%"
BOXES = (("1. causes", ("shared: one cell", "pipette, 3 fills:", "3 times, not 1.7"), READ),
         ("2. sums", ("squares in g", "two nitrogens:", "0.0107 ± 0.0005"), SPREAD),
         ("3. products", ("squares in " + P, "ball: 1" + P + " in $d$", "is 3" + P + " in $V$"), SPREAD),
         ("4. the rest", ("one step each", "pH ± 0.02:", "4.6" + P + " in the acid"), SPREAD),
         ("5. bent", ("both ends", "the bottle:", "202 to 442 days"), MEAN))


@figure("f3-06-summary-map", size=(FULL, 1.75), kind="drawing",
        alt="Five boxes in a row, joined by arrows. 1, causes: one cause, one cell, as with a pipette used three times. 2, sums: squares in grams, the gap of 0.0107 "
            "gram, good to 0.0005. 3, products: squares in percent, 1 percent in the diameter of a ball becomes 3 in its volume. 4, the rest: one step for each input, 0.02 in pH "
            "becomes 4.6 percent. 5, bent: both ends or a crowd, 202 to 442 days.")
def summary_map(c):
    for i, (head, words, colour) in enumerate(BOXES):
        x = i * STEP
        c.rounded_rect(x - 2.4, 0, x + 2.4, 4.4, 0.25, color=colour, width=1.0, fill=tint(colour, 0.88))
        c.text((x, 3.8), head, color=colour)
        for k, word in enumerate(words):
            c.text((x, 2.75 - k), word, size="scriptsize")
        if i:
            c.arrow((x - STEP + 2.45, 2.2), (x - 2.45, 2.2), width=1.0)
