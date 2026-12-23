"""O1, Chapter 9, fig:eli-ask. Three questions, in order, and what each answer does to the four ways."""

from _o1_09 import CENTRE, GO, IN, arrow, number, page, tint, words

from chb.figlib import FULL, figure

ROWS = (("Which", "carbon atom?", CENTRE, (("no H next door", "no E2, no E1"), ("free, one group", "no SN1, no E1"), ("three groups", "no SN2"))),
        ("Which", "partner?", IN, (("strong base", "E2 grows"), ("good nucleophile,", "weak base: SN2"), ("the solvent only", "SN1 and E1"))),
        ("How warm?", "", GO, (("warmer", "a little more alkene"),)))


@figure("o1-09-ask-in-this-order", size=(FULL, 2.3), kind="drawing",
        alt="Three rows with numbers. 1, Which carbon atom? No hydrogen next door: no E2 and no E1. Free with one group: no SN1 and no E1. Three groups: no SN2. 2, Which partner? Strong base: E2 "
            "grows. Good nucleophile and weak base: SN2. The solvent only: SN1 and E1. 3, How warm? Warmer: a little more alkene.")
def ask(c):
    page(c, FULL, 2.3)
    top, h = 5.8, 1.9
    for k, (a, b, colour, boxes) in enumerate(ROWS):
        y = top - 0.95 - h * k
        number(c, 0.45, y, k + 1, 0.26)
        words(c, 0.95, y + (0.22 if b else 0), a, colour, "right")
        if b:
            words(c, 0.95, y - 0.24, b, colour, "right")
        for i, (p, q) in enumerate(boxes):
            x = 3.75 + 3.2 * i
            c.rounded_rect(x, y - 0.68, x + 3.0, y + 0.68, 0.12, fill=tint(colour, 0.9), color=colour, width=0.9)
            words(c, x + 1.5, y + 0.24, p)
            words(c, x + 1.5, y - 0.26, q)
        if k < 2:
            arrow(c, (0.45, y - 0.45), (0.45, y - h + 0.45), "mutedtext")
