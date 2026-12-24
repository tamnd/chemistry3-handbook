"""A2, Chapter 4, fig:frg-jump-or-not. Five carbonyl compounds for the question who has a hydrogen atom on carbon 4."""

from _a2_04 import FULL, GREY, figure, page, put, words

FIVE = (("pentanal", "pentanal"), ("butanone", "butan-2-one"), ("4-methylpentan-2-one", "4-methylpentan-2-one"),
        ("methyl propanoate", "methyl-propanoate"), ("2-ethylbutanal", "2-ethylbutanal"))


@figure("a2-04-problem-jump-or-not", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Five skeletal formulas with names: pentanal, butanone, 4-methylpentan-2-one, methyl propanoate and 2-ethylbutanal.")
def five(c):
    page(c, FULL, 2.4)
    for k, (name, file) in enumerate(FIVE):
        x, y = (2.3 + 4.43 * k, 4.8) if k < 3 else (4.5 + 4.43 * (k - 3), 1.75)
        c.rounded_rect(x - 2.1, y - 1.4, x + 2.1, y + 1.25, 0.12, color=GREY, width=0.8, fill="white")
        put(c, file, x, y + 0.2, 0.72)
        words(c, x, y - 1.05, name)
