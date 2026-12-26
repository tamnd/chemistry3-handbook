"""M1, Chapter 12, fig:rop-error-six. Lactide and cyclohexane, two rings of six, and four questions."""

from _m1_12 import FULL, GREY, ONE, RIGHT, TWO, W, WRONG, cross, figure, hook, page, panel, shape, words

ROWS = (("atoms in the ring", "6", "6"), ("flat groups in the ring", "two esters", "none"), ("strain", "yes", "nearly none"), ("a bond that an end attacks", "C=O", "none"))


@figure("m1-12-error-six-never-opens", size=(FULL, 2.35), kind="structure",
        alt="A table with two rings of six. Lactide has two flat ester groups, strain, and a C=O group that the end of a chain attacks; it opens. Cyclohexane has no flat group, nearly no strain and no bond to attack; it does not open.")
def f(c):
    page(c, FULL, 2.35)
    xs = (7.4, 11.3)
    for x, name, record, colour in ((xs[0], "L-lactide", "l-lactide", ONE), (xs[1], "cyclohexane", "cyclohexane", TWO)):
        panel(c, x - 1.85, 0.05, x + 1.85, 5.9, colour, 0.95)
        words(c, x, 5.55, r"\textbf{" + name + "}", colour)
        shape(c, record, x, 4.3, bond=0.52)
    for k, (q, a, b) in enumerate(ROWS):
        y = 2.85 - 0.56 * k
        c.segment((0.1, y + 0.28), (W - 0.1, y + 0.28), color="#D4D4D8", width=0.7)
        words(c, 0.2, y, q, pos="right")
        words(c, xs[0], y, a)
        words(c, xs[1], y, b)
    y = 0.5
    c.segment((0.1, y + 0.33), (W - 0.1, y + 0.33), color="#D4D4D8", width=0.7)
    words(c, 0.2, y, r"\textbf{does it open?}", pos="right")
    hook(c, xs[0], y, colour=RIGHT)
    cross(c, xs[1], y, colour=WRONG)
    assert GREY
