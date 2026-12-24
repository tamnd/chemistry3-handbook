"""F6, Chapter 2, fig:alc-check-who-wrote. Three invented books with their clues."""

from _f6_02 import FULL, GREY, WOOD, card, figure, page, say, tint

BOOKS = (("Book 1", ("one copy, about 50 years", "younger than the writer", "", "a friend names it in a letter", "while the writer is alive", "", "all its words are older", "than the writer")),
         ("Book 2", ("ten titles under one name", "", "two of them say the", "opposite of each other", "", "some words are 200 years", "younger than others")),
         ("Book 3", ("one copy, 500 years", "younger than the writer", "", "nobody quotes it,", "and no list names it", "", "its words are common", "in every century")))


@figure("f6-02-check-who-wrote", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="Three books. Book 1: one copy about 50 years younger than the writer; a friend names it in a letter while the writer is alive; all its words are older than the writer. "
            "Book 2: ten titles under one name, two contradict each other, some words are 200 years younger than others. Book 3: one copy 500 years younger, nobody quotes it, its words are common in every century.")
def who(c):
    page(c, FULL, 2.55)
    for k, (name, words) in enumerate(BOOKS):
        x0 = 0.1 + 4.45 * k
        card(c, x0, 0.15, x0 + 4.25, 4.35, GREY, 0.96)
        for j in range(3 if k == 1 else 1):
            c.polygon([(x0 + 1.25 + 0.14 * j, 4.65 + 0.14 * j), (x0 + 2.85 + 0.14 * j, 4.65 + 0.14 * j), (x0 + 2.85 + 0.14 * j, 5.85 + 0.14 * j), (x0 + 1.25 + 0.14 * j, 5.85 + 0.14 * j)],
                      color=WOOD, fill=tint(WOOD, 0.75 - 0.1 * j), width=1.0)
        d = 0.28 if k == 1 else 0
        say(c, x0 + 2.05 + d, 5.27 + d, r"\textbf{" + name + "}")
        y = 3.95
        for line in words:
            if line:
                say(c, x0 + 2.12, y, line)
                y -= 0.45
            else:
                y -= 0.24
