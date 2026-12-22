"""F1, Chapter 3, fig:bal-small-numbers. The first and the third equation: permanganate against peroxide, and what the burette says."""

from _f1_03 import FAMILY, GREEN, PURPLE, RED, SHAPES

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
assert FAMILY[1][:2] == (-2, -1) and FAMILY[5][:2] == (-2, -5)


@figure("f1-03-small-numbers", size=(FULL, 1.9), kind="particles",
        alt="Two rows. First equation: two permanganate ions and one peroxide molecule, marked as balanced and not found. Third equation: two permanganate ions and "
            "five peroxide molecules, marked as balanced and found.")
def small_numbers(c):
    for y, k, name, word, col in ((3.4, 1, "first", "balanced, not found", RED), (1.0, 5, "third", "balanced, and found", GREEN)):
        c.text((-0.2, y), name, pos="left", gap=0)
        for i in range(2):
            c.rounded_rect(0.2 + 2.1 * i, y - 0.55, 2.0 + 2.1 * i, y + 0.55, 0.2, color=PURPLE, fill=tint(PURPLE, 0.75), width=1.1)
            c.label((1.1 + 2.1 * i, y), r"\mathrm{MnO_4^-}", pos="center", size="footnotesize")
        for i in range(k):
            ch.molecule(c, (5.7 + 1.75 * i, y), "H2O2", r=0.42, shapes=SHAPES)
        c.text((14.3, y), word, pos="right", gap=0, color=col)
    c.text((2.2, 4.7), "permanganate", pos="center")
    c.text((9.2, 4.7), "peroxide", pos="center")
    c.text((14.3, 4.7), "in the titration", pos="right", gap=0)
    c.view(-1.8, 19.4, 0.2, 5.1)
