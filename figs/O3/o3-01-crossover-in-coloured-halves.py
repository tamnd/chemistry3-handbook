"""O3, Chapter 1: crossover in coloured halves."""

from _o3_01 import frame, page, pair, words

from chb.figlib import FULL, figure

def many(c, x, y, row, across, step=0.95):
    for i, kinds in enumerate(row.split()):
        pair(c, x + step * (i % across), y - 0.8 * (i // across), kinds, r=0.29)


@figure("o3-01-crossover-in-coloured-halves", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Left, before the reaction: four pairs with two dark halves and four pairs with two light halves. An arrow up right to "
            "the case where the halves stay together: four dark pairs, no mixed pair and four light pairs. An arrow down right to "
            "the case where they part and join by chance: two dark pairs, four mixed pairs and two light pairs.")
def crossover_in_coloured_halves(c):
    page(c, FULL, 2.7)
    frame(c, 0.12, 0.9, 3.0, 5.9, k=0.97)
    many(c, 1.08, 4.6, "dd ll ll dd dd ll ll dd", 2)
    words(c, 1.56, 5.45, "before")
    for y, title, row, tell in ((4.95, "the halves stay together", "dd ll dd ll ll dd ll dd", "4 dark, 0 mixed, 4 light"), (1.55, "they part and join by chance", "dl ll dd ld ld dd dl ll", "2 dark, 4 mixed, 2 light")):
        frame(c, 4.6, y - 1.45, 13.47, y + 1.55, k=0.97)
        words(c, 4.9, y + 1.1, title, pos="right")
        many(c, 5.4, y + 0.25, row, 4)
        words(c, 9.3, y - 0.15, tell, pos="right")
    c.arrow((3.15, 3.9), (4.45, 4.7), color="ink", width=0.9)
    c.arrow((3.15, 2.9), (4.45, 2.0), color="ink", width=0.9)
