"""P4, Chapter 15, fig:clo-what-else. Three disturbances and the simple answer to each."""

from _p4_15 import FULL, NEW, OLD, card, page, tint

from chb.figlib import figure


@figure("p4-15-what-else-could-move-it",
        size=(FULL, 2.35),
        aspect="auto",
        kind="drawing",
        alt="Three cards. Warmth: 5 degrees make a factor of 1.5; answer: set the pairs side by side and change places. Old "
        "peroxide: half its strength is gone; answer: one bottle for both rows. Your eyes: you see what you hope; answer: read "
        "the film with a friend who does not know.")
def what_else_could_move_it(c):
    page(c, FULL, 2.35)
    for x, name, trouble, answer in (
        (0.1, "warmth", ("5 °C make a", "factor of 1.5"), ("pairs side by side,", "places changed")),
        (4.6, "old peroxide", ("half its strength", "may be gone"), ("one bottle for", "both rows")),
        (9.1, "your eyes", ("you see what", "you hope for"), ("film, and a friend", "who does not know")),
    ):
        card(c, x, 0.2, x + 4.25, 5.7, "muted", "white")
        c.text((x + 2.12, 5.3), name, pos="center")
        for y, words, col in ((3.15, trouble, OLD), (0.45, answer, NEW)):
            card(c, x + 0.2, y, x + 4.05, y + 1.75, col, tint(col, 0.93))
            for i, w in enumerate(words):
                c.text((x + 2.12, y + 1.15 - 0.52 * i), w, pos="center")
        c.path([(x + 2.12, 3.05), (x + 2.12, 2.32)], color="muted", width=1.2, arrow="->")
