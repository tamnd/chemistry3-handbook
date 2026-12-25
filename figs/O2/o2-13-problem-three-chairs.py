"""O2, Chapter 13, fig:sug-problem-three-chairs. β-Mannose, β-galactose, and a chair with a group on the side where no bond can be."""

from _o2_13 import Chair, page, panel, tag

from chb.figlib import FULL, figure

H = 1.55


@figure("o2-13-problem-three-chairs", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three chairs, A, B and C. In A one OH stands up at the front right corner. In B one OH stands up at the left corner. In C a group hangs straight down at the left corner, although this corner points up.")
def three(c):
    page(c, FULL, H)
    for n, (sugar, letter, wrong) in enumerate((("man", "A", None), ("gal", "B", None), ("gal", "C", 4))):
        x = 2.25 + 4.48 * n
        panel(c, x - 2.2, 0.05, x + 2.2, 3.88)
        Chair(c, x + 0.05, 1.85, sugar, "b", 1.05, mark=False, wrong=wrong, turn=-35.0 if wrong else -20.0)
        tag(c, letter, x - 1.95, 3.55)
