"""Q1, Chapter 3, fig:ope-error-uncertainty-is-dirt. Wrong: a clumsy hand bumps the electron. Right: many equal boxes looked at once, and dots apart."""

from _q1_03 import GREY, INK, RIGHT, SQUARE, W95, WRONG, crossed, dot, draws, electron, hard, page, sign, square, text, tint

from chb.figlib import figure

H = 2.4
SPOTS = draws(square(1), 12, 14)
assert max(SPOTS) - min(SPOTS) > 0.4


@figure("q1-03-error-uncertainty-is-dirt", size=(W95, H), kind="drawing",
        alt="Left, crossed out: a hand with a stretched finger pushes an electron away in a box. Right: twelve small equal boxes in three rows, each with one dot, and the dots lie at different places. Under them all dots together "
            "in one row.")
def dirt(c):
    page(c, W95, H)
    sign(c, 0.4, 5.65, False)
    text(c, 0.75, 5.65, "a clumsy look", WRONG, "right", gap=0)
    hard(c, 0.45, 4.55, 1.1, 4.4)
    hand = [(0.75, 3.55), (1.45, 3.72), (1.95, 3.45), (2.75, 2.62), (2.62, 2.42), (1.95, 2.95), (2.0, 2.55), (1.82, 2.42), (1.6, 2.75), (1.5, 2.4), (1.32, 2.38), (1.22, 2.75), (0.75, 2.7)]
    c.path(hand, closed=True, color=INK, fill=tint(GREY, 0.75), width=1.1)
    electron(c, 3.05, 2.2, 0.22, INK)
    c.arrow((3.35, 2.0), (4.2, 1.45), color=INK, width=1.3)
    crossed(c, 0.6, 1.0, 4.4, 4.45)
    text(c, 2.5, 0.42, "a better hand would help", WRONG)
    c.segment((5.3, 0.4), (5.3, 5.8), color=GREY, width=0.5)
    sign(c, 6.0, 5.65, True)
    text(c, 6.35, 5.65, "twelve equal boxes, one look at each", RIGHT, "right", gap=0)
    for i, u in enumerate(SPOTS):
        x0, y0 = 6.0 + 1.68 * (i % 4), 4.35 - 1.0 * (i // 4)
        hard(c, x0, x0 + 1.3, y0, y0 + 0.62, w=0.09)
        dot(c, x0 + 1.3 * u, y0 + 0.25, 0.085)
    hard(c, 7.0, 11.4, 1.05, 1.75, w=0.12)
    for u in SPOTS:
        dot(c, 7.0 + 4.4 * u, 1.35, 0.085)
    text(c, 9.2, 0.42, "all results together: a spread", SQUARE)
