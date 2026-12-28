"""E3, Chapter 9, fig:nos-opening. One lunch and two people. The one with a cold finds no word for apple."""

from _e3_09 import FULL, GREY, INK, SMELL, apple, chip, face, figure, page, panel, words


@figure("e3-09-opening-two-bites", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Two people with an apple each. The left one is well and finds five words: apple, sweet, a bit sour, wet, it crunches. "
            "The right one has a red nose and a scarf and finds the last four. The place of the word apple is empty.")
def opening(c):
    page(c, FULL, 2.45)
    for x, name, ill in ((3.4, "no cold", False), (10.06, "a cold since Tuesday", True)):
        panel(c, x - 3.2, 0.15, x + 3.2, 5.55, GREY, 0.96)
        words(c, x, 5.9, name)
        face(c, x - 1.9, 3.7, 0.95, ill)
        apple(c, x - 1.9, 1.35, 0.42, bite=True)
        if ill:
            chip(c, x + 1.1, 4.9, "", GREY, wide=2.0, fill="white", dash="dashed")
        else:
            chip(c, x + 1.1, 4.9, "apple", SMELL, wide=2.0)
        for k, t in enumerate(("sweet", "a bit sour", "wet", "it crunches")):
            chip(c, x + 1.1, 3.95 - 0.95 * k, t, INK, wide=2.0, fill="white")
