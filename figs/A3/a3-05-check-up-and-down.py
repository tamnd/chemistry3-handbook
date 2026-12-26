"""A3, Chapter 5, fig:glw-check-arrows. For the check question: four ladders, each with an arrow up and an arrow down."""

from _a3_05 import FULL, GLOW, GREY, IN, page, words

from chb.figlib import figure


@figure("a3-05-check-up-and-down", size=(FULL, 2.6), kind="drawing",
        alt="Four ladders with two levels, numbered 1 to 4. In each a violet arrow goes up and a blue arrow goes down. In 1 "
            "the arrow down is a little shorter than the arrow up. In 2 it is much shorter. In 3 it is longer. In 4 both "
            "arrows are short, and the one down is the shorter one.")
def fig(c):
    page(c, FULL, 2.6)
    for i, (gap, a, b) in enumerate(((3.0, 0.55, 0.55), (2.6, 1.2, 0.75), (3.0, 0.2, -0.75), (1.7, 0.4, 0.4))):
        x, y = 0.6 + 3.25 * i, 1.7
        for z in (y, y + gap):
            c.segment((x, z), (x + 2.4, z), color="ink", width=1.6)
        c.arrow((x + 0.7, y), (x + 0.7, y + gap + a), color=IN, width=2.0)
        c.arrow((x + 1.7, y + gap), (x + 1.7, y + b), color=GLOW, width=2.0)
        if b > 0:
            c.segment((x + 1.3, y + b), (x + 2.1, y + b), color=GREY, width=0.7)
        else:
            c.segment((x + 1.3, y + b), (x + 2.1, y + b), color=GREY, width=0.7)
        c.segment((x + 0.3, y + gap + a), (x + 1.1, y + gap + a), color=GREY, width=0.7)
        words(c, x + 1.2, 0.45, str(i + 1))
