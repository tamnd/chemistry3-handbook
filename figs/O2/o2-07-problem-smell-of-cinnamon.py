"""O2, Chapter 7, fig:ald-problem-cinnamon. Cinnamaldehyde."""

from _o2_07 import FULL, figure, page, phenyl, say

WIDTH = 0.8 * FULL
H = 1.45


@figure("o2-07-problem-smell-of-cinnamon", size=(WIDTH, H), aspect="auto", kind="structure",
        alt="Cinnamaldehyde: a benzene ring at the left, then a C=C, then a CHO group at the right end.")
def draw(c):
    page(c, WIDTH, H)
    phenyl(c, 3.9, 1.9, 0.84, 3)
    say(c, 5.38, 0.35, "cinnamaldehyde")
