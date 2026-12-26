"""F6, Chapter 14, fig:wim-answer-books. The shares of women in the two invented books."""

from _f6_14 import FULL, SOFT, WOMAN, bar, figure, page, say, tint

ROWS = (("book A", 1, 40), ("book B", 6, 60), ("book B without the page", 2, 56))


@figure("f6-14-answer-two-books", size=(FULL, 0.85), aspect="auto", kind="graph",
        alt="Three bars. Book A: 1 of 40, 2.5 percent. Book B: 6 of 60, 10 percent. Book B without the page Women in chemistry: 2 of 56, 3.6 percent.")
def shares(c):
    page(c, FULL, 0.85)
    c.segment((4.4, 0.1), (4.4, 2.05), color=SOFT, width=1.0)
    for k, (words, a, n) in enumerate(ROWS):
        bar(c, 4.4, 1.75 - 0.62 * k, 0.5 * 100 * a / n, 0.38, WOMAN if k < 2 else tint(WOMAN, 0.45), words)
        say(c, 4.55 + 50 * a / n, 1.75 - 0.62 * k, rf"{a} of {n}, {100 * a / n:.2g}\%", pos="right")
