"""F5, Chapter 10: the idea that each cell has fifteen copies left, and six cells of the program."""

from _f5_10 import BAD, CHOSEN, FINE, GOOD, STRUT, Dice, copy, page

from chb.figlib import FULL, figure


@figure("f5-10-error-half-means-fifteen", size=(FULL, 2.55), kind="particles",
        alt="Left, under the word wrong, six cells that all have fifteen filled dots and fifteen open rings. Right, under the words what comes out, six cells of "
            "the program with 15, 16, 10, 19, 15 and 13 filled dots in changing places.")
def error(c):
    page(c, FULL, 2.55)
    dice = Dice(10)
    for side, words, color in ((0, "wrong: 15 in each cell", BAD), (6.7, "what comes out", GOOD)):
        c.text((side + 3.25, 6.1), STRUT + words, color=color)
        counts = []
        for i in range(6):
            x0, y0 = side + 0.1 + 2.17 * (i % 3), 3.35 - 2.85 * (i // 3)
            c.rounded_rect(x0, y0 + 0.3, x0 + 2.05, y0 + 2.3, 0.25, color="muted", width=0.8, fill="#F6F9FC")
            left = [dice.next() >= 0.5 for _ in range(30)] if side else [j % 2 == 0 for j in range(30)]
            counts.append(sum(left))
            for j, here in enumerate(left):
                copy(c, x0 + 0.23 + 0.318 * (j % 6), y0 + 2.02 - 0.36 * (j // 6), here, r=0.11)
            c.text((x0 + 1.02, y0 + 0.02), str(counts[-1]), color=CHOSEN, size=FINE)
        assert counts == ([15, 16, 10, 19, 15, 13] if side else [15] * 6)
    c.segment((6.64, 0.2), (6.64, 6.3), color="light", width=0.9)
