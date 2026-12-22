"""F3, Chapter 7, fig:rep-three-ways-to-hide-it. What a reader still knows after 0.3 ± 0.4 mg/L was written in three other ways."""

from _f3_07 import GOOD, MEAN, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HEADS = ("the value", "the doubt", "what the test can see")
ROWS = [("0.3 mg/L, u = 0.4 mg/L", ("yes", "yes", "yes")), ("< 1 mg/L", ("no", "no", "yes")), ("0 mg/L", ("no", "no", "no")),
        ("not found", ("no", "no", "no"))]


@figure("f3-07-three-ways-to-hide-it", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A table of four ways to write one result, and what the reader learns. The value with its uncertainty tells the value, the doubt "
            "and what the test can see. Less than 1 tells only what the test can see. The zero and the words not found tell none of the "
            "three.")
def three_ways_to_hide_it(c):
    f = ph.Frame(c, (0, 12), (0, 5.4))
    xs = (5.1, 7.3, 10.2)
    for x, head in zip(xs, HEADS):
        c.text(f(x, 5.0), head, pos="center", size="footnotesize")
    c.segment(tuple(f(0, 4.5)), tuple(f(12, 4.5)), width=0.7)
    for i, (words, cells) in enumerate(ROWS):
        y = 3.9 - 1.1 * i
        c.text(f(0.1, y), words, pos="right", gap=0, color=GOOD if i == 0 else "ink")
        for x, cell in zip(xs, cells):
            colour = GOOD if cell == "yes" else MEAN
            c.polygon([f(x - 0.55, y - 0.4), f(x + 0.55, y - 0.4), f(x + 0.55, y + 0.4), f(x - 0.55, y + 0.4)],
                      fill=tint(colour, 0.8), color=colour, width=0.8)
            c.text(f(x, y), "kept" if cell == "yes" else "lost", pos="center", size="footnotesize", color=colour)
