"""F6, Chapter 14, fig:wim-error-nobody. The idea of a single woman, and numbers with their dates."""

from _f6_14 import FULL, GREY, SLIP, SOFT, SOURCE, WOMAN, bold, box, figure, page, person, say

FACTS = (("about 1200 BCE", "a woman in Babylon at a vessel for perfume"), ("1904", "about 150 women with papers in one society"), ("1904", "19 names under one petition"), ("1900 to 1904", "8.8 of 100 doctorates in the United States"),
         ("1920", "21 women become fellows of that society"))


@figure("f6-14-error-nobody-was-there", size=(FULL, 1.6), aspect="auto", kind="story",
        alt="On the left one woman stands by herself in an empty frame, with the words: the idea. On the right are five lines with dates: about 1200 BCE a woman in Babylon at a vessel for perfume; 1904 about 150 women with papers in one society; 1904 nineteen names under one petition; 1900 to 1904 8.8 of 100 doctorates in the United States; 1920 21 women become fellows.")
def nobody(c):
    page(c, FULL, 1.6)
    box(c, 0.1, 0.25, 3.3, 3.45, SLIP, "white", 1.4)
    person(c, 1.7, 0.65, WOMAN, 1.5)
    say(c, 1.7, 3.75, bold("the idea"), color=SLIP)
    say(c, 1.7, 2.95, "the exception", color=GREY)
    say(c, 4.0, 3.75, bold("what the sources say"), pos="right", color=SOURCE)
    for k, (date, words) in enumerate(FACTS):
        y = 3.1 - 0.62 * k
        say(c, 4.0, y, bold(date), pos="right", color=SOURCE)
        say(c, 6.6, y, words, pos="right")
        c.segment((4.0, y - 0.31), (13.4, y - 0.31), color=SOFT, width=0.6)
