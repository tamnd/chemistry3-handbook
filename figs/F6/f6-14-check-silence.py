"""F6, Chapter 14, fig:wim-check-silence. The four steps of the check question, from what we have to what somebody concludes."""

from _f6_14 import FULL, GREY, arrow, bold, figure, page, say, tint, SOURCE, box

STEPS = (("a", "no record of a dining club", "there was no club"), ("b", "no name from Africa in the list", "nobody who worked there got the prize"), ("c", "no names of the people at the pump", "they did nothing that mattered"),
         ("d", "no thanks for breaking the ore", "the paper does not say who broke it"))


@figure("f6-14-check-silence", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="Four rows with an arrow between what we have and what somebody concludes. a: no record of a dining club, there was no club. b: no name from Africa in the list, nobody who worked there got the prize. c: no names of the people at the pump, they did nothing that mattered. d: no thanks for breaking the ore, the paper does not say who broke it.")
def silence(c):
    page(c, FULL, 1.45)
    say(c, 0.7, 3.4, "we have", pos="right", color=GREY)
    say(c, 7.45, 3.4, "somebody concludes", pos="right", color=GREY)
    for k, (letter, have, then) in enumerate(STEPS):
        y = 2.8 - 0.72 * k
        box(c, 0.1, y - 0.28, 6.0, y + 0.28, SOURCE, tint(SOURCE, 0.93), 0.9)
        say(c, 0.3, y, bold(letter) + "  " + have, pos="right")
        arrow(c, (6.1, y), (7.2, y), GREY, 1.4)
        box(c, 7.3, y - 0.28, 13.4, y + 0.28, GREY, "white", 0.9)
        say(c, 7.45, y, then, pos="right")
