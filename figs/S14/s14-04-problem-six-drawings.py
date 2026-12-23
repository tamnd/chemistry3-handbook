"""S14, Chapter 4, fig:shr-problem-six-drawings. Six drawings: two are right, two are not finished, two have a mistake."""

from _s14_04 import H2S, N2, Dots, draw, page, words
from chb.figlib import FULL, figure

A = Dots([("N", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0)], {(0, 1): 1, (0, 2): 1, (0, 3): 1})
C = Dots([("O", 0, 0), ("C", 1, 0), ("O", 2, 0)], {(0, 1): 1, (1, 2): 1}, [6, 0, 6])
D = Dots([("H", 0, 0), ("Cl", 1.1, 0)], {(0, 1): 1}, [0, 4])
F = Dots([("H", 0, 0), ("H", 1, 0), ("O", 2, 0)], {(0, 1): 1, (1, 2): 1}, [0, 0, 4])
SIX = [(A, "a", 0, 0.45), (H2S, "b", 0, 0.3), (C, "c", -0.98, 0), (D, "d", -0.54, 0), (N2, "e", -0.49, 0), (F, "f", -0.98, 0)]
assert [(d.brought, d.drawn) for d, *_ in SIX] == [(8, 6), (8, 8), (16, 16), (8, 6), (10, 10), (8, 8)]
assert [d.full for d, *_ in SIX] == [False, True, False, False, True, False] and C.around(1) == 4 and F.around(1) == 4


@figure("s14-04-problem-six-drawings", size=(FULL, 2.3), kind="drawing",
        alt="Six drawings. a: N with three lines to H and no dots. b: S with two lines to H and two lone pairs. c: O, C, O with one line on "
            "each side and three lone pairs on each O. d: H and Cl with one line and two lone pairs on Cl. e: N and N with three lines and "
            "one lone pair each. f: H, H, O in a row with two lines and two lone pairs on O.")
def six(c):
    page(c, FULL, 2.3)
    for k, (d, name, dx, dy) in enumerate(SIX):
        x, y = 2.6 + 4.3 * (k % 3), 4.3 - 2.95 * (k // 3)
        draw(c, d, (x + dx, y + dy), bond=0.98)
        words(c, (x - 1.75, y + 0.95), name, colour="muted")
