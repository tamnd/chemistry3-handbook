"""F5, Chapter 10: the rule of Metropolis as a way with two forks."""

from _f5_10 import CHOSEN, FINE, GOOD, LOST, STRUT, die, page

from chb.figlib import FULL, figure


def box(c, x, y, w, h, words, color="ink", fill="white"):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.15, color=color, width=1.1, fill=fill)
    for i, line in enumerate(words):
        c.text((x, y + 0.22 * (len(words) - 1) - 0.44 * i), STRUT + line, size=FINE)


@figure("f5-10-accept-or-stay", size=(FULL, 2.9), kind="drawing",
        alt="A chart with two forks. Try a move. First fork, does the energy rise? If no, go. If yes, throw the dice: is the number smaller than e to the "
            "minus Delta E over k T? If yes, go. If no, stay. The three ways meet in one box at the bottom: count where you are now.")
def way(c):
    page(c, FULL, 2.9)
    box(c, 1.6, 6.3, 2.6, 0.8, ["try a move"], fill="#F1F5F9")
    box(c, 6.1, 6.3, 3.5, 0.8, ["Does the energy rise?"], color=CHOSEN)
    box(c, 11.05, 6.3, 3.6, 1.5, ["Is the number", "of the dice under", "the chance to climb?"], color=CHOSEN)
    c.arrow((2.95, 6.3), (4.3, 6.3), color="ink", width=1.2)
    c.arrow((7.9, 6.3), (9.2, 6.3), color="ink", width=1.2)
    c.text((8.5, 6.58), STRUT + "yes", size=FINE)
    die(c, 8.5, 5.55, 0.62)
    box(c, 6.1, 3.6, 2.9, 0.8, ["go to the new level"], color=GOOD, fill="#E6F2F1")
    box(c, 11.95, 3.6, 2.1, 0.8, ["stay"], color=LOST, fill="#FBEBD8")
    c.arrow((6.1, 5.85), (6.1, 4.05), color=GOOD, width=1.6)
    c.text((5.95, 5.0), STRUT + "no", size=FINE, pos="left", gap=0)
    c.arrow((10.0, 5.5), (7.6, 3.8), color=GOOD, width=1.6)
    c.text((9.0, 4.35), STRUT + "yes", size=FINE, pos="right", gap=0)
    c.arrow((11.95, 5.5), (11.95, 4.05), color=LOST, width=1.6)
    c.text((12.1, 4.8), STRUT + "no", size=FINE, pos="right", gap=0)
    box(c, 6.73, 1.0, 12.6, 0.9, ["count the level where you are now"], fill="#F1F5F9")
    c.arrow((6.1, 3.15), (6.1, 1.5), color="ink", width=1.2)
    c.arrow((11.95, 3.15), (11.95, 1.5), color="ink", width=1.2)
    c.path([(0.6, 1.5), (0.6, 5.85)], color="muted", width=1.0, arrow="->")
    c.text((0.8, 3.6), STRUT + "then again", size=FINE, pos="right", gap=0, color="muted")
