"""F6, Chapter 13, fig:nmt-magda. What the lecture of 1953 says about Magda Staudinger, and what the diploma has room for."""

from _f6_13 import CREAM, FULL, GREY, MARK, SOURCE, WOOD, bold, box, figure, page, person, rect, say, tint

ROWS = (("how long", ["25 years of work together"]), ("looked", ["with light, with ultraviolet light", "and with the electron microscope"]), ("wrote", ["``these and a series of books''"]),
        ("thought", ["``the originator in particular of", "new considerations'' on the giants", "of living things"]))


@figure("f6-13-magda-staudinger", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Left a bust without a face and four lines from the lecture of 1953: 25 years of work together; looked with light, ultraviolet light and the electron microscope; wrote these and a series of books; thought new considerations on "
            "the giants of living things. Right a diploma with one line for a name, Hermann Staudinger, and an empty dashed field beside it.")
def magda(c):
    page(c, FULL, 2.6)
    box(c, 0.05, 0.1, 8.5, 6.5, GREY, "white", 0.8)
    person(c, 0.95, 4.75, MARK, 1.2)
    say(c, 1.9, 5.65, bold("Magda Staudinger, plant scientist"), pos="right", size="small")
    say(c, 1.9, 5.2, "in the lecture of her husband, page 398", pos="right", color=GREY)
    y = 4.3
    for name, words in ROWS:
        say(c, 0.3, y, name, pos="right", color=SOURCE)
        say(c, 2.0, y, words, pos="right")
        y -= 0.42 * len(words) + 0.32
    box(c, 9.0, 0.9, 13.4, 6.0, WOOD, CREAM, 2.2)
    box(c, 9.2, 1.1, 13.2, 5.8, WOOD, CREAM, 0.7)
    say(c, 11.2, 5.2, "The Nobel Prize")
    say(c, 11.2, 4.78, "in Chemistry 1953")
    rect(c, 9.6, 3.35, 12.8, 4.05, WOOD, "white", 1.0)
    say(c, 11.2, 3.7, bold("Hermann Staudinger"))
    rect(c, 9.6, 2.1, 12.8, 2.8, GREY, tint(GREY, 0.95), 0.9, dash="dashed")
    say(c, 11.2, 2.45, "no second name", color=GREY)
    say(c, 11.2, 0.4, "our drawing of a diploma", color=GREY)
