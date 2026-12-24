"""F6, Chapter 2, fig:alc-check-fair-judge. Five reproaches to a court physician of the year 820, and who knew what."""

from _f6_02 import FULL, GREY, SOURCE, card, figure, page, say

ROWS = (("You did not know what mercury", "does to the nerves.", "Nobody knew it", "in the year 820."), ("You had a book on the shelf that", "says that mercury can kill.", "It was written in the third", "century, and people read it."),
        ("You should have counted how many", "took it and how many died.", "The dead could be counted.", "Nobody counted like this."), ("You saw the emperor grow thin and", "wild, and you kept silent.", "People at court saw it", "every day."),
        ("You should have known that", "gold is an element.", "The word had another", "meaning then."))


@figure("f6-02-check-fair-judge", size=(FULL, 2.95), aspect="auto", kind="story",
        alt="Five reproaches, and beside each of them what was known. Mercury and the nerves: nobody knew it. The book on the shelf: it was written in the third century. Counting the dead: nobody counted like this. "
            "The emperor grew thin: people at court saw it. Gold is an element: the word had another meaning then.")
def judge(c):
    page(c, FULL, 2.95)
    say(c, 0.85, 7.15, "somebody of today says", pos="right", color=GREY)
    say(c, 8.05, 7.15, "what was known in 820", pos="right", color=SOURCE)
    for k, (a, b, d, e) in enumerate(ROWS):
        y = 5.55 - 1.33 * k
        card(c, 0.1, y, 7.5, y + 1.18, GREY, 0.96)
        card(c, 7.75, y, 13.3, y + 1.18, SOURCE, 0.95)
        say(c, 0.4, y + 0.6, r"\textbf{" + str(k + 1) + "}", color=GREY)
        say(c, 0.85, y + 0.81, [a, b], pos="right")
        say(c, 8.05, y + 0.81, [d, e], pos="right", color=SOURCE)
