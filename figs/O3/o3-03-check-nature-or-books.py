"""O3, Chapter 3: check nature or books."""

from _o3_03_draw import FULL, page, GREY, lines, words, figure


@figure("o3-03-check-nature-or-books", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Six numbered cards. 1: the hill is 12.5 kJ/mol high. 2: most of the hill is push. 3: one C-H bond of methylamine "
            "is longer than the others. 4: the lost loan costs 20.5 kJ/mol. 5: at 298 K, 5 of 1000 molecules are within 10 "
            "degrees of a top. 6: the loan is the true cause of the hill. Under them two empty boxes.")
def check_nature_or_books(c):
    page(c, FULL, 2.55)
    cards = (["The hill is", "12.5 kJ/mol high."], ["Most of the hill", "is push."], ["One C$-$H bond of methyl-", "amine is longer."], ["The lost loan", "costs 20.5 kJ/mol."], ["At 298 K, 5 of 1000 are", "within 10° of a top."], ["The loan is the true", "cause of the hill."])
    for k, rows in enumerate(cards):
        x, y = 2.35 + 4.45 * (k % 3), 5.55 - 1.55 * (k // 3)
        c.rounded_rect(x - 2.1, y - 0.62, x + 2.1, y + 0.62, 0.1, color=GREY, width=0.8, fill="white")
        words(c, x - 1.98, y + 0.36, str(k + 1), "mutedtext", pos="right")
        lines(c, x + 0.1, y, rows)
    for x, text in ((3.45, "a measurement can decide it"), (10.15, "first name the rule")):
        c.rounded_rect(x - 3.2, 0.3, x + 3.2, 2.75, 0.1, color="ink", width=1.1)
        words(c, x, 2.4, text)
