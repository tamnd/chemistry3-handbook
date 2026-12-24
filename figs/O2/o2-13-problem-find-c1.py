"""O2, Chapter 13, fig:sug-problem-find-c1. Four drawings for the first problem. A and C are α-glucose, B is β-galactose, D is α-mannose."""

from _o2_13 import Chair, Flat, page, panel, tag

from chb.figlib import FULL, figure

H = 3.1


@figure("o2-13-problem-find-c1", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four drawings of sugars without numbers. A is a flat ring with the oxygen atom at the back right. B is a chair that stands on its head. C is a flat ring on its head, with the oxygen atom at the lower left. D is a chair with the oxygen atom at the back right.")
def four(c):
    page(c, FULL, H)
    for n, letter in enumerate("ABCD"):
        x, y = 3.4 + 6.65 * (n % 2), 5.9 - 3.95 * (n // 2)
        panel(c, x - 3.25, y - 1.9, x + 3.25, y + 1.9)
        tag(c, letter, x - 2.95, y + 1.55)
        if letter == "A":
            Flat(c, x, y, "glc", "a", 1.1, mark=False)
        elif letter == "B":
            Chair(c, x, y, "gal", "b", 1.1, mark=False, paper=True)
        elif letter == "C":
            Flat(c, x, y, "glc", "a", 1.1, mark=False, paper=True)
        else:
            Chair(c, x, y, "man", "a", 1.1, mark=False)
