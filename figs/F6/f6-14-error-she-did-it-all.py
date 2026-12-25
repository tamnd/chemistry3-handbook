"""F6, Chapter 14, fig:wim-error-all. The angry sentence and the sources, for Ball, Humphrey and Horovitz."""

from _f6_14 import FULL, W, SLIP, SOURCE, bold, figure, page, say, table

ROWS = (("Alice Ball", ["He took her work and", "left out her name."], ["Dean's papers do not name her.", "Hollmann says in 1922 that it was hers."]), ("Edith Humphrey", ["Her proof lay in a box, and", "she lost a prize."], ["Two crystals of the kind. Two men", "in the same laboratory missed it."]),
        ("Stefanie Horovitz", ["The work was hers alone."], ["Two names at the head of the paper."]))


@figure("f6-14-error-she-did-it-all", size=(FULL, 1.45), aspect="auto", kind="story",
        alt="A table with three women. Alice Ball: the angry sentence says that he took her work and left out her name; the sources say that Dean's papers do not name her and that Hollmann gave it to her in 1922. Edith Humphrey: the sentence says that her proof lay in a box and she lost a prize; the sources have two crystals of the kind, and two men who missed it as well. Stefanie Horovitz: the sentence says that the work was hers alone; the paper has two names at its head.")
def angry(c):
    page(c, FULL, 1.45)
    table(c, 0.05, 3.62, (3.0, 4.6, W - 7.7), ("", "", ""), ROWS, lead=0.62)
    say(c, 3.17, 3.31, bold("the angry sentence"), pos="right", color=SLIP)
    say(c, 7.77, 3.31, bold("the sources"), pos="right", color=SOURCE)
