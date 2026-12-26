"""M1, Chapter 8, fig:cei-two-reasons. The ceiling and the tearing of a bond, side by side."""

from _m1_08 import FULL, ONE, TWO, W, figure, free, page, strand, words

ROWS = (("what happens", "one unit after the other leaves", "a bond breaks somewhere"),
        ("what it needs", "a living end", "much heat, or oxygen, or light"),
        ("what comes out", "the monomer", "pieces of many sizes"),
        ("which number tells", "the ceiling temperature", "the energy of the weakest bond"))


@figure("m1-08-two-reasons-to-fall-apart", size=(FULL, 2.2), kind="drawing",
        alt="A table with two columns. Unzip: one unit after the other leaves, needs a living end, gives the monomer, and the ceiling temperature tells when. Tear: a bond breaks somewhere, needs much heat or oxygen or light, gives pieces of many sizes, and the energy of the weakest bond tells.")
def f(c):
    page(c, FULL, 2.2)
    x1, x2 = 5.9, 10.75
    words(c, x1, 5.2, r"\textbf{unzip}", ONE)
    words(c, x2, 5.2, r"\textbf{tear}", TWO)
    strand(c, [(4.3 + 0.27 * j, 4.55 + (0.12 if j % 2 else 0)) for j in range(6)], "x*", 0.1)
    for p in ((6.4, 4.75), (6.9, 4.45), (7.4, 4.7)):
        free(c, p)
    for a, b in ((8.9, 5), (10.45, 3), (11.45, 5)):
        strand(c, [(a + 0.27 * j, 4.55 + (0.12 if j % 2 else 0)) for j in range(b)], "--", 0.1)
    c.segment((0.2, 4.05), (W - 0.2, 4.05), color="muted", width=0.9)
    for k, (name, a, b) in enumerate(ROWS):
        y = 3.55 - 0.82 * k
        words(c, 0.25, y, name, "mutedtext", "right")
        words(c, x1, y, a)
        words(c, x2, y, b)
        if k < 3:
            c.segment((0.2, y - 0.41), (W - 0.2, y - 0.41), color="muted", width=0.4)
