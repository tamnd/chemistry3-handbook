"""F6, Chapter 14, fig:wim-check-door. The four doors with an empty box, and the four cases of the check question."""

from _f6_14 import DOORS, FULL, GREY, SOURCE, bold, box, door, figure, page, say

CARDS = (("a", "pump, 1672"), ("b", "lecture, one name"), ("c", "no bench"), ("d", "poster, one of four"))


@figure("f6-14-check-door", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Four shut doors with the words work, print, citation, schoolbook, and an empty box before each. Above them four cards: a, pump, 1672; b, lecture, one name; c, no bench; d, poster, one of four.")
def check(c):
    page(c, FULL, 1.6)
    for k, d in enumerate(DOORS):
        x = 1.75 + 3.3 * k
        letter, words = CARDS[k]
        box(c, x - 1.55, 3.4, x + 1.55, 3.95, SOURCE, "white")
        say(c, x, 3.67, bold(letter) + "  " + words)
        door(c, x - 0.4, 0.2, 1.1, 2.1, sign=d)
        box(c, x + 0.45, 0.5, x + 1.15, 1.2, GREY, "white", 1.1, "dashed")
