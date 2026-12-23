"""P4, Chapter 6, fig:nev-four-ways. Four ways to look for a hidden substance: what each shows and how it can fool."""

from _p4_06 import BACK, FORWARD, FULL, HIDDEN, UNDER, card, lines, page, tint

from chb.figlib import figure

ROWS = (("Catch it", ("add something that", "eats B"), ("the rate or the", "product changes"), ("the catcher opens", "a way of its own")),
        ("Mark it", ("put in a rare", "kind of atom"), ("what goes to and fro", "without a loss"), ("the mark can spread", "in another way")),
        ("See it", ("make much of it", "with a flash"), ("how long it stays", ""), ("a dead end can have", "a colour too")),
        ("Make it", ("from another source", ""), ("each step by itself", ""), ("the other source brings", "helpers of its own")))


@figure("p4-06-four-ways-to-find", size=(FULL, 2.9), kind="map",
        alt="A table of four ways. Catch it: add something that eats B; the rate or the product changes; the catcher may open a way of its own. Mark it: put in "
            "a rare kind of atom; it shows what goes to and fro; the mark can spread in another way. See it: a flash; how long it stays; a dead end can have a "
            "colour too. Make it from another source: each step by itself; the other source brings helpers of its own.")
def ways(c):
    page(c, FULL, 2.9)
    for x, words, col in ((2.6, "what you do", "ink"), (6.1, "what it shows", FORWARD), (9.75, "how it can fool you", BACK)):
        c.text((x, 7.0), words, pos="right", gap=0, color=col)
    for i, (name, *cells) in enumerate(ROWS):
        y = 6.55 - 1.62 * i
        c.path([(0.1, y - 1.45), (2.3, y - 1.45), (2.3, y), (0.1, y)], closed=True, color=None, fill=tint(HIDDEN, 0.85), layer=UNDER)
        c.text((1.2, y - 0.72), name, pos="center", color=HIDDEN)
        card(c, 2.4, y - 1.45, 13.3, y)
        for x, words in zip((2.6, 6.1, 9.75), cells, strict=True):
            words = [q for q in words if q]
            lines(c, x, y - (0.5 if len(words) == 2 else 0.72), *words, step=0.46)
