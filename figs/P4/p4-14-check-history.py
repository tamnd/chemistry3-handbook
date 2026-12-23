"""P4, Chapter 14, fig:osc-check-history. Three doubts and three tests to join."""

from _p4_14 import BACK, FORWARD, FULL, card, lines, page, tint

from chb.figlib import figure

DOUBTS = (("A", "It is dust, or bubbles,", "or the wall."), ("B", "It breaks the second", "law."), ("C", "The instrument plays", "a trick."))
TESTS = (("1", "Follow the fuel. Does it", "ever go up?"), ("2", "Take a second signal", "of another kind."), ("3", "Filter, stir, and use", "another vessel."))


@figure("p4-14-check-history", size=(FULL, 2.3), kind="drawing",
        alt="Two columns of cards. Doubts: A, it is dust, or bubbles, or the wall. B, it breaks the second law. C, the instrument plays a trick. Tests: "
            "1, follow the fuel, does it ever go up. 2, take a second signal of another kind. 3, filter, stir, and use another vessel.")
def match(c):
    page(c, FULL, 2.3)
    for x, rows, colour, words in ((0.2, DOUBTS, BACK, "the doubt"), (7.6, TESTS, FORWARD, "the test")):
        c.text((x + 2.85, 5.55), words, pos="center", color=colour)
        for i, (name, *text) in enumerate(rows):
            y = 3.65 - 1.72 * i
            card(c, x, y, x + 5.7, y + 1.5, colour, tint(colour, 0.95))
            c.text((x + 0.45, y + 0.75), name, pos="center", color=colour)
            lines(c, x + 0.95, y + 1.0, *text, step=0.5)
