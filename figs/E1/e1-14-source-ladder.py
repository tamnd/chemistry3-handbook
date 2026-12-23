"""E1, Chapter 14, fig:day-source-ladder. Five voices, with what each one can tell and what it cannot."""

from _e1 import page
from _e1_14 import GOOD, STOP, box, cross, say, tick

from chb.figlib import FULL, figure

ROWS = (("a label", "what is in this pack", "what it does to you"), ("a law", "what may be in a pack, and how much", "what is in your pack"),
        ("an authority", "what many studies say of many people", "what holds for you"), ("a paper", "what one group measured, and how", "if it holds elsewhere"),
        ("an advertisement", "what the seller wants you to think", "what others measured"))


@figure("e1-14-source-ladder", size=(FULL, 2.35), kind="drawing",
        alt="A table with five rows. " + " ".join(f"{a[0].upper() + a[1:]} can tell {b}. It cannot tell {d}." for a, b, d in ROWS))
def ladder(c):
    page(c, FULL, 2.35)
    x = (0.1, 3.3, 9.1, 13.36)
    tick(c, (3.65, 5.52), 0.14)
    say(c, 4.0, 5.5, "it can tell", GOOD, pos="right")
    cross(c, (9.45, 5.5), 0.12)
    say(c, 9.8, 5.5, "it cannot tell", STOP, pos="right")
    for k, row in enumerate(ROWS):
        y1 = 5.05 - 0.98 * k
        for i, words in enumerate(row):
            box(c, x[i], y1 - 0.86, x[i + 1] - (0.1 if i < 2 else 0), y1, fill=("#E5E7EB", "#EAF4F3", "#FBEBF0")[i], width=0.7)
            say(c, x[i] + 0.2, y1 - 0.43, words, pos="right")
