"""Q2, Chapter 6, fig:ens-two-become-one. The change of the standard state when two molecules join."""

from _q2_06 import FULL, GREY, SMALL, TURN, figure, page, words

H = 2.55


@figure("q2-06-two-become-one", size=(FULL, H), kind="energy-profile",
        alt="Two levels on the left, two on the right. On the left stand A and B, and with 1 mole per litre they lie 15.9 kilojoules per mole higher than at 1 bar, two times 7.96. On the right stands AB, and it lies 7.96 higher. "
            "So the step from A and B to AB is 7.96 lower with 1 mole per litre.")
def f(c):
    page(c, H)
    k = 0.155
    a, b = 1.6, 3.55
    up, down = a + 2 * 7.96 * k, b + 7.96 * k
    c.segment((1.3, a), (5.0, a), width=1.8)
    c.segment((1.3, up), (5.0, up), width=1.8, color=TURN)
    c.segment((8.0, b), (11.7, b), width=1.8)
    c.segment((8.0, down), (11.7, down), width=1.8, color=TURN)
    for x, y in ((5.0, a), (5.0, up)):
        c.segment((x, y), (8.0, b if y == a else down), width=0.8, dash="dashed", color=GREY)
    c.arrow((2.0, a), (2.0, up), color=TURN, width=1.6)
    words(c, 2.2, (a + up) / 2, r"$2\times7.96$ = 15.9", pos="right", color=TURN)
    c.arrow((9.9, b), (9.9, down), color=TURN, width=1.6)
    words(c, 10.1, (b + down) / 2, "7.96", pos="right", color=TURN)
    words(c, 3.15, a - 0.4, "A + B, each at 1 bar")
    words(c, 3.15, up + 0.4, "A + B, each at 1 mol/L", color=TURN)
    words(c, 9.85, b - 0.4, "AB at 1 bar")
    words(c, 9.85, down + 0.4, "AB at 1 mol/L", color=TURN)
    words(c, 0.6, 5.95, r"$G$ in kJ/mol", pos="right")
    words(c, 6.73, 0.35, "the step from A + B to AB is an example, and only the shifts are to scale", size=SMALL, color=GREY)
