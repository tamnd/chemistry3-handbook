"""F6, Chapter 1, fig:fcm-not-in-pot. What the crust says stands in the pot; four questions stand outside of it."""

from _f6_01 import FULL, GREY, SOURCE, card, figure, page, pot, say

ASK = ((0.1, 5.0, "Who stirred it?"), (0.1, 2.6, "For whom?"), (9.35, 5.0, "Did it taste good?"), (9.35, 2.6, "Who was allowed to drink?"))


@figure("f6-01-not-in-the-pot", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="A cut pot with a crust. Inside it stand the words barley, sprouted, brewed. Around it are four dashed boxes with questions: Who stirred it? For "
            "whom? Did it taste good? Who was allowed to drink?")
def outside(c):
    page(c, FULL, 2.7)
    pot(c, 6.75, 0.6, 2.25, crust=(0.1, 0.8))
    say(c, 6.75, 3.2, ["barley", "sprouted", "brewed"], color=SOURCE, lead=0.55, size="small")
    for x, y, words in ASK:
        card(c, x, y - 0.45, x + 4.0, y + 0.45, GREY, 0.97, dash="dashed")
        say(c, x + 2.0, y, words, color=GREY)
    say(c, 6.75, 0.25, "the crust says what", color=SOURCE)
    say(c, 6.75, 5.9, "the crust does not say who, for whom, or how it was", color=GREY)
