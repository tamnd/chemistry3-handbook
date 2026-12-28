"""Q2, Chapter 2, fig:lev-lifted. The determinant of HF and four others made from it."""
from _q2_02 import FULL, HF, STRUT, WAVE, figure, levels, lines, page


@figure("q2-02-pairs-lifted-into-empty-levels", size=(FULL, 2.75), kind="drawing",
        alt="Five stacks of six levels. In the first the three lower levels hold a pair each and the three upper ones are empty. In the second one electron stands in an empty level, in the third a pair, "
            "in the fourth two pairs, and in the fifth three electrons. Dashed rings mark the places that they left.")
def lifted(c):
    page(c, FULL, 2.75)
    cases = ((("HF",), ()), (("one lifted",), ((2, 3, 0),)), (("a pair lifted",), ((2, 3, 0), (2, 3, 1))), (("two pairs", "lifted"), ((2, 3, 0), (2, 3, 1), (1, 4, 0), (1, 4, 1))),
             (("three electrons", "lifted"), ((2, 3, 0), (2, 3, 1), (1, 4, 0))))
    for i, (words, moved) in enumerate(cases):
        x = 2.0 + 2.62 * i
        heights = levels(c, x, 1.55, 0.72, 3, 3, moved, gap=0.75)
        lines(c, x, 0.75, *words, color=WAVE if i else HF)
    c.text((0.05, heights[4]), STRUT + "empty", pos="right", gap=0, color="muted")
    c.text((0.05, heights[1]), STRUT + "full", pos="right", gap=0, color="muted")
