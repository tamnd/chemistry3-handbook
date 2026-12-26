"""F6, Chapter 14, fig:wim-field. The strip of the fourteen chapters with "room" in colour, and its three questions."""

from _f6_14 import FULL, SOURCE, W, figure, page, say, strip


@figure("f6-14-field-room", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="Fourteen fields in two rows of seven, each with a year and one word. The last field, today, room, is in blue. Under the strip stand three questions: who is in the list, who is missing, how would you know.")
def room(c):
    page(c, FULL, 1.45)
    at = strip(c, 0.0, W, 3.6, 14)
    x, y = at[14]
    c.segment((x, y - 0.55), (x, 0.82), color=SOURCE, width=1.4)
    c.segment((2.2, 0.82), (x, 0.82), color=SOURCE, width=1.4)
    for u, words in ((2.2, "who is in the list?"), (6.6, "who is missing?"), (11.2, "how would you know?")):
        c.segment((u, 0.82), (u, 0.62), color=SOURCE, width=1.4)
        say(c, u, 0.36, words, color=SOURCE, size="small")
