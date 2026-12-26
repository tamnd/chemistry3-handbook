"""B2, Chapter 12: the start of the game with strips and its two moves."""

from _b2_12 import GREY, LEAF, arrow, page, panel, tint, words

from chb.figlib import FULL, figure

H = 2.6
S = 0.42


def row(c, x, y, n, fill="white"):
    for k in range(n):
        c.polygon([(x + k * S, y), (x + (k + 1) * S, y), (x + (k + 1) * S, y + S), (x + k * S, y + S)], fill=fill, color="ink", width=1.0)


@figure("b2-12-lab-strips-of-carbon", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: five rows of three squares. Middle: the move join, two rows of three become one row of six. Right: the move hand on two, a row of six gives two squares to a row of three, "
            "and there are a four and a five.")
def strips(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.1, 2.9, "the start"), (3.1, 7.3, "join"), (7.5, 13.36, "hand on two")):
        panel(c, x0, 0.1, x1, 6.5, GREY, 0.97)
        words(c, 0.5 * (x0 + x1), 6.1, t)
    for k in range(5):
        row(c, 0.87, 4.95 - 0.95 * k, 3)
    row(c, 3.65, 4.6, 3)
    row(c, 5.45, 4.6, 3)
    arrow(c, (5.2, 4.3), (5.2, 3.2), "mutedtext", 1.4)
    row(c, 3.95, 2.5, 6)
    words(c, 5.2, 1.5, r"$3 + 3 = 6$", "mutedtext")
    row(c, 7.95, 4.6, 4)
    row(c, 7.95 + 4 * S, 4.6, 2, tint(LEAF, 0.55))
    row(c, 11.4, 4.6, 3)
    c.path([(10.05, 5.12), (10.6, 5.5), (11.3, 5.45), (11.75, 5.1)], color=LEAF, width=1.4, arrow="->")
    arrow(c, (10.4, 4.3), (10.4, 3.2), "mutedtext", 1.4)
    row(c, 7.95, 2.5, 4)
    row(c, 10.75, 2.5, 3)
    row(c, 10.75 + 3 * S, 2.5, 2, tint(LEAF, 0.55))
    words(c, 10.4, 1.5, "6 and 3 become 4 and 5", "mutedtext")
