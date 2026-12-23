"""A2, Chapter 5, fig:ifr-check-higher-lower. Five pairs of bonds, drawn with the thickness of the spring and the size of the ball."""

from _a2_05 import FULL, GREY, SIZE, WIDTH, ball, page, spring, text

from chb.figlib import figure

H = 3.1
PAIRS = ((("C", "H", 500, "-"), ("C", "D", 500, "-")), (("C", "C", 350, "-"), ("C", "C", 1590, "$\\equiv$")), (("C", "O", 500, "-"), ("C", "O", 1200, "=")),
         (("O", "H", 770, "-"), ("C", "H", 500, "-")), (("O", "H", 770, "-"), ("C", "O", 1200, "=")))


@figure("a2-05-check-higher-lower", size=(FULL, H), kind="drawing",
        alt="Five rows with two bonds each, as balls and springs: C-H and C-D, C-C and a triple bond of carbon, C-O and C=O, O-H and C-H, O-H and C=O. A thicker spring is stiffer. The number of newtons per metre stands over each spring.")
def pairs(c):
    page(c, FULL, H)
    for k, pair in enumerate(PAIRS):
        y = 7.2 - 1.5 * k
        text(c, 0.4, y, str(k + 1), size="normalsize")
        for x, (a, b, stiff, sign) in zip((3.6, 9.4), pair, strict=True):
            spring(c, x - 1.1 + SIZE[a], x + 1.1 - SIZE[b], y, stiff, coils=6)
            ball(c, x - 1.1, y, a)
            ball(c, x + 1.1, y, b)
            text(c, x, y + 0.42, f"{stiff} N/m")
            text(c, x + 2.35, y, f"{a}{sign}{b}", size="small")
        if k:
            c.segment((0.1, y + 0.82), (WIDTH - 0.1, y + 0.82), color=GREY, width=0.4)
