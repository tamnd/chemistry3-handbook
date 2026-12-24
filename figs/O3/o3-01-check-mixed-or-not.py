"""O3, Chapter 1: check mixed or not."""

from _o3_01 import frame, page, pair, words

from chb.figlib import FULL, figure


@figure("o3-01-check-mixed-or-not", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Three flasks with 16 pairs of halves each. The task is to count the pairs with two dark halves, the mixed pairs and "
            "the pairs with two light halves.")
def check_mixed_or_not(c):
    page(c, FULL, 1.75)
    rows = ("dd ll ll dd ll dd dd ll dd ll dd ll ll dd ll dd", "dl ld dd dl ll dl ld ll ld dd ld dl dd ll dd ll dl".rsplit(" ", 1)[0], "ll dd dl dd dd ll ll ld dd ll dd ld ll dl ll dd")
    for k, row in enumerate(rows):
        x0 = 0.12 + 4.52 * k
        frame(c, x0, 0.15, x0 + 4.32, 4.3, k=0.97)
        words(c, x0 + 0.4, 3.9, str(k + 1), "mutedtext")
        for i, kinds in enumerate(row.split()):
            pair(c, x0 + 0.86 + 0.87 * (i % 4), 3.35 - 0.86 * (i // 4), kinds, r=0.27)
