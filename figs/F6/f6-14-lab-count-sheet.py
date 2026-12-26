"""F6, Chapter 14, fig:wim-lab-sheet. The sheet for the count, with the rule on top and three invented lines."""

from _f6_14 import FULL, GREY, SOURCE, W, WOOD, bold, figure, page, rect, say, table

RULE = ("a law with a name", "a unit", "a thing", "only below a picture", "again on another page")
ROWS = (("A. Alder", "31", "man", "Lyon", "a law"), ("B. Birk", "31", "woman", "not in the book", "a picture"), ("C. Cedar", "58", "not known", "Kolkata", "a method"), ("", "", "", "", ""), ("", "", "", "", ""))


@figure("f6-14-lab-count-sheet", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A sheet. On top stands the rule: does a law with a name count, a unit, a thing, somebody only below a picture, somebody again on another page, each with boxes for yes and no. Below is a table with the columns name, page, who, place of work, named for. Three invented lines are filled in, and two are empty.")
def sheet(c):
    page(c, FULL, 2.4)
    rect(c, 0.05, 0.1, W - 0.05, 6.0, WOOD, "white", 1.2)
    say(c, 0.3, 5.65, bold("The rule: does it count?"), pos="right", color=SOURCE)
    for k, words in enumerate(RULE):
        x, y = 0.3 + 6.6 * (k % 2), 5.15 - 0.5 * (k // 2)
        say(c, x, y, words, pos="right")
        for j, w in enumerate(("yes", "no")):
            u = x + 4.0 + 1.1 * j
            rect(c, u, y - 0.12, u + 0.24, y + 0.12, GREY, "white", 0.9)
            say(c, u + 0.32, y, w, pos="right", color=GREY)
    low = table(c, 0.3, 3.75, (3.0, 1.5, 2.4, 3.4, 2.5), ("name", "page", "who", "place of work", "named for"), ROWS, lead=0.52)
    say(c, 0.3, low - 0.25, "the names are invented", pos="right", color=GREY)


