"""S14, Chapter 4, fig:shr-six-plus-six. Two clear cards with six dots each, side by side and pushed together."""

from _s14_04 import LONE, SHARED, page, words
from chb.figlib import FULL, figure

W, H, Y, OVER = 2.4, 2.1, 0.8, 1.05
# the places of the dots on the left card, from its lower left corner; the right card is its mirror image
LEFT = [(0.45, 0.45), (0.45, 1.05), (0.45, 1.65), (0.98, 1.05), (W - 0.32, 0.7), (W - 0.32, 1.4)]
RIGHT = [(W - a, b) for a, b in LEFT]


def card(c, x, dots, colour):
    c.rounded_rect(x, Y, x + W, Y + H, 0.14, color=colour, width=1.4)
    for a, b in dots:
        c.circle((x + a, Y + b), 0.11, color=colour, fill=colour, width=0.3)


def on(x, first, second):
    """How many dots of the two cards lie on the card with its left edge at x."""
    return sum(x < u + a < x + W for u, dots in ((first, LEFT), (second, RIGHT)) for a, _ in dots)


@figure("s14-04-six-plus-six", size=(FULL, 1.4), kind="drawing",
        alt="Left, two clear cards side by side, with six dots on each. Right, the same cards pushed together. Four dots lie in the part "
            "that belongs to both cards, four lie only on the left card and four only on the right one.")
def cards(c):
    page(c, FULL, 1.4)
    for a, b, n in ((0.35, 3.05, 6), (8.1, 8.1 + W - OVER, 8)):
        assert on(a, a, b) == on(b, a, b) == n
        card(c, a, LEFT, SHARED)
        card(c, b, RIGHT, LONE)
        for x, up, ink in ((a, False, SHARED), (b, n == 8, LONE)):
            y = Y + H + 0.15 if up else Y - 0.15
            s = 0.1 if up else -0.1
            c.path([(x + 0.05, y), (x + 0.05, y + s), (x + W - 0.05, y + s), (x + W - 0.05, y)], color=ink, width=0.9)
            words(c, (x + W / 2, y + (0.24 if up else -0.42)), str(n), colour=ink)
    c.arrow((6.1, Y + H / 2), (7.5, Y + H / 2), color="ink", width=1.2)
