"""F6, Chapter 10, fig:dye-field. The strip of the fourteen chapters with "money" in colour, and its three questions."""

from _f6_10 import FULL, SOURCE, W, figure, page, say, strip


@figure("f6-10-field-money", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="Fourteen fields in two rows of seven, each with a year and one word. The tenth field, 1856, money, is in blue. Under the strip stand three questions: who pays, who earns, who is not asked.")
def money(c):
    page(c, FULL, 1.45)
    at = strip(c, 0.0, W, 3.6, 10)
    x, y = at[10]
    c.segment((x, y - 0.55), (x, 0.82), color=SOURCE, width=1.4)
    c.segment((2.2, 0.82), (11.3, 0.82), color=SOURCE, width=1.4)
    for u, words in ((2.2, "who pays?"), (6.75, "who earns?"), (11.3, "who is not asked?")):
        c.segment((u, 0.82), (u, 0.62), color=SOURCE, width=1.4)
        say(c, u, 0.36, words, color=SOURCE, size="small")
