"""O2, Chapter 13, fig:sug-four-drawings. β-Glucose as a ladder, as a flat ring, as a chair and as a skeleton with wedges, all with the same numbers."""

from _o2_13 import Chair, Flat, Skeleton, ladder, page, panel, say

from chb.figlib import FULL, figure

H = 2.35


@figure("o2-13-one-sugar-four-drawings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four drawings of glucose with the numbers 1 to 6 at the carbon atoms. A ladder with CHO at the top and OH right, left, right, right. A flat ring with OH up at carbon 1, down at 2, up at 3, down at 4 and CH2OH up at 5. A chair in which all these groups point outward. "
            "A six-cornered ring with full and broken wedges. A green disc lies on carbon 1 in all four.")
def four(c):
    page(c, FULL, H)
    for x0, x1, words in ((0.05, 2.62, "ladder"), (2.74, 5.95, "flat ring"), (6.07, 10.03, "chair"), (10.15, 13.41, "skeleton")):
        panel(c, x0, 0.62, x1, 5.85)
        say(c, (x0 + x1) / 2, 0.28, words)
    ladder(c, 1.52, 3.25, "RLRR", step=0.78, numbers=True)
    Flat(c, 4.35, 3.1, "glc", "b", 1.0, numbers=True)
    Chair(c, 8.07, 3.05, "glc", "b", 0.98, numbers=True)
    Skeleton(c, 11.78, 3.15, "glc", "b", 0.76, numbers=True)
