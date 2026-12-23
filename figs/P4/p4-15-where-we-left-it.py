"""P4, Chapter 15, fig:clo-where-we-left-it. What P2, Chapter 6, left on the table: what we know, and what stayed open."""

from _p4_15 import FULL, NEW, OLD, card, lines, page, tint

from chb.figlib import figure


@figure("p4-15-where-we-left-it",
        size=(FULL, 2.35),
        aspect="auto",
        kind="drawing",
        alt="Two columns of cards. We know: a slow reaction makes iodine and a fast one takes it away; the wait is the vitamin C "
        "divided by the rate; one time is one rate. Still open: two groups give two orders for the iodide, two or one; does the"
        " peroxide count; what are the single steps.")
def where_we_left_it(c):
    page(c, FULL, 2.35)
    for x, words, col, rows in (
        (
            0.15,
            "we know",
            NEW,
            (
                ("A slow reaction makes iodine,", "a fast one takes it away."),
                ("The wait is the vitamin C", "divided by the rate."),
                ("One time is one rate.",),
            ),
        ),
        (
            6.95,
            "still open",
            OLD,
            (("The order in iodide:", "two (2019) or one (2025)?"), ("Does the peroxide count?",), ("What are the single steps?",)),
        ),
    ):
        c.text((x + 3.18, 5.6), words, pos="center", color=col)
        for i, text in enumerate(rows):
            y = 3.72 - 1.72 * i
            card(c, x, y, x + 6.36, y + 1.45, col, tint(col, 0.95))
            lines(c, x + 0.4, y + 0.725 + 0.25 * (len(text) - 1), *text, step=0.5)
