"""F2, Chapter 13, fig:was-may-it. Two questions before something from a home experiment of this volume goes into the sink."""

from _f2_01 import HOT, OIL
from _f2_13 import GOOD, tint, words

from chb.figlib import FULL, figure

ASK = [["Is it only water, salt,", "sugar or food colour?"], ["Is it food, cold cooking oil,", "paper or sand?"], ["Then it is", "something else."]]
END = [(["sink, and water", "after it"], GOOD), (["bin, or where the town", "collects it"], OIL), (["it stays in its container;", "ask the collection point"], HOT)]


@figure("f2-13-may-it-go-down", size=(0.88 * FULL, 2.35), kind="map",
        alt="Two questions from top to bottom, for a leftover of a home experiment. Is it only water, salt, sugar or food colour? Then the sink, and water after it. Is it food, cold cooking "
            "oil, paper or sand? Then the bin, or the place where the town collects it. Everything else stays in its container, and you ask the collection point.")
def may_it(c):
    c.view(0, 11.8, 0, 6.3)
    for i, (ask, (end, colour)) in enumerate(zip(ASK, END, strict=True)):
        y = 5.4 - 2.15 * i
        c.rounded_rect(0.3, y - 0.65, 5.0, y + 0.65, 0.15, fill=tint("ink", 0.92), width=0.9)
        words(c, 2.65, y + 0.2 * (len(ask) - 1), ask, step=0.42)
        c.arrow((5.05, y), (6.85, y), color=colour, width=1.3)
        if i < 2:
            words(c, 5.9, y + 0.28, "yes", color=colour)
        c.rounded_rect(6.9, y - 0.65, 11.6, y + 0.65, 0.15, fill=tint(colour, 0.85), color=colour, width=1.0)
        words(c, 9.25, y + 0.2 * (len(end) - 1), end, step=0.42)
        if i < 2:
            c.arrow((2.65, y - 0.68), (2.65, y - 1.47), width=1.1)
            words(c, 3.05, y - 1.07, "no")
