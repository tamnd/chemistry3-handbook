"""F6, Chapter 11, fig:irb-notebook. Who asked, who brought the proof and who got the prize, in the four stories of the chapter."""

from _f6_11 import CREAM, FULL, GREY, INK, SOURCE, WOOD, bold, figure, page, rect, say

COLS = ((0.15, "the story"), (3.0, "asked or saw it first"), (6.6, "brought the proof"), (10.75, "the prize"))
ROWS = ((["radium"], ["M. and P. Curie"], ["M. Curie, Demarçay,", "Debierne"], ["M. Curie, 1911"]),
        (["the number", "of the place"], ["van den Broek"], ["Moseley"], ["nobody"]),
        (["lead with", "two weights"], ["Fajans, Soddy"], ["Horovitz, Hönigschmid,", "Gleditsch, Lembert, Richards"], ["Soddy, 1921"]),
        (["the nucleus", "that splits"], ["Noddack"], ["Hahn, Strassmann,", "Meitner, Frisch"], ["Hahn, 1944"]))


@figure("f6-11-the-number-in-two-hands", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A table with four rows. Radium: M. and P. Curie saw it first; M. Curie, Demarçay and Debierne brought the proof; prize M. Curie, 1911. The number of the place: van den Broek; Moseley; nobody. Lead with two weights: Fajans and Soddy; Horovitz, Hönigschmid, Gleditsch, Lembert and Richards; prize Soddy, 1921. "
            "The nucleus that splits: Noddack; Hahn, Strassmann, Meitner and Frisch; prize Hahn, 1944.")
def hands(c):
    page(c, FULL, 2.6)
    rect(c, 0.02, 0.05, 13.44, 6.5, WOOD, CREAM, 1.0)
    rect(c, 10.6, 0.05, 13.44, 6.5, None, "#E8EEF9", 0)
    rect(c, 0.02, 0.05, 13.44, 6.5, WOOD, None, 1.0)
    for x, name in COLS:
        say(c, x, 6.1, bold(name), pos="right")
    for k, row in enumerate(ROWS):
        y = 5.0 - 1.42 * k
        c.segment((0.1, y + 0.72), (13.36, y + 0.72), color="#D9C3A0", width=0.8)
        for (x, _), words in zip(COLS, row):
            say(c, x, y + (0.21 if len(words) == 2 else 0), words, pos="right", color=SOURCE if x > 10 else INK)
