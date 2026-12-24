"""F6, Chapter 1, fig:fcm-check-pot. One pot and four sentences about it, for the check of the reader. All invented."""

from _f6_01 import FULL, GREY, card, figure, page, pot, say

SAID = ("There was barley in the pot.", "Something with fat was in it.", "The pot is 5,000 years old.", "It belonged to a rich woman.")


@figure("f6-01-check-pot", size=(FULL, 2.1), aspect="auto", kind="story",
        alt="A cut pot with a crust, and four cards. 1: There was barley in the pot. 2: Something with fat was in it. 3: The pot is 5,000 years old. 4: It "
            "belonged to a rich woman.")
def check(c):
    page(c, FULL, 2.1)
    pot(c, 2.3, 0.7, 2.0, crust=(0.08, 0.75))
    for k, words in enumerate(SAID):
        y = 4.6 - 1.2 * k
        card(c, 5.4, y - 0.42, 13.2, y + 0.42, GREY)
        say(c, 5.75, y, str(k + 1), color=GREY)
        say(c, 6.3, y, words, pos="right", size="small")
