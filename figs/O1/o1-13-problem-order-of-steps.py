"""O1, Chapter 13, fig:oxy-problem-order. A start, an aim and three cards for a plan in three steps."""

from _o1_13 import arrow, lines, page, shape, tint, words

from chb.figlib import FULL, figure

H = 1.75
CARDS = (("A", ["methoxide", "in methanol"]), ("B", ["borane,", "then peroxide"]), ("C", ["tosyl", "chloride"]))


@figure("o1-13-problem-order-of-steps", size=(FULL, H), aspect="auto", kind="structure",
        alt="On the left the start, but-1-ene, and on the right the aim, 1-methoxybutane. Between them three cards: A, methoxide in methanol. B, borane, then peroxide. C, tosyl chloride.")
def order_of_steps(c):
    page(c, FULL, H)
    shape(c, "but-1-ene", 1.15, 2.6, bond=0.62)
    words(c, 1.15, 1.1, "but-1-ene", "mutedtext")
    shape(c, "1-methoxybutane", 11.85, 2.6, bond=0.58)
    words(c, 11.85, 1.1, "1-methoxybutane", "mutedtext")
    for k, (letter, rows) in enumerate(CARDS):
        x = 3.75 + 2.52 * k
        c.rounded_rect(x - 1.15, 1.7, x + 1.15, 3.6, 0.14, fill=tint("accent", 0.9), color="accent", width=0.9)
        words(c, x - 0.95, 3.32, letter, "accent")
        lines(c, x, 2.45, rows)
    arrow(c, (2.7, 0.45), (9.9, 0.45), "mutedtext")
    words(c, 6.6, 0.85, "in which order?", "mutedtext")
