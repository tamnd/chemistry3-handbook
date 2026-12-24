"""F6, Chapter 10, fig:dye-check-commission. Check question: three voices and three things that one can check."""

from _f6_10 import FULL, GREY, SOFT, bold, box, figure, page, person, say

VOICES = (("a", ["``we are not paid", "a sufficient sum''"]), ("b", ["they take the money", "with intent to defraud"]), ("c", ["``a fair, open, and", "voluntary trade''"]))
ASK = ("the sum of one field", "the books of the factory", "who may say no")


@figure("f6-10-check-commission", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="Three dashed busts without names with three speech boxes. a: we are not paid a sufficient sum. b: they take the money with intent to defraud. c: a fair, open and voluntary trade. Under them three cards with things to look at: "
            "the sum of one field, the books of the factory, who may say no.")
def commission(c):
    page(c, FULL, 2.2)
    for k, (letter, words) in enumerate(VOICES):
        x = 0.05 + 4.52 * k
        box(c, x, 3.85, x + 4.3, 5.45, GREY, "#FAFAF7", 1.0, r=0.2)
        c.polygon([(x + 0.95, 3.87), (x + 1.35, 3.87), (x + 0.9, 3.45)], color=GREY, fill="#FAFAF7", width=1.0)
        c.segment((x + 0.97, 3.87), (x + 1.33, 3.87), color="#FAFAF7", width=1.8)
        say(c, x + 0.12, 4.65, bold(f"({letter})"), pos="right", size="small")
        say(c, x + 2.48, 4.86, words)
        person(c, x + 0.75, 2.1, GREY, 1.1, "dashed")
        say(c, x + 1.6, 2.85, ["a planter, a ryot", "or an officer?"], pos="right", color=GREY)
        box(c, x, 0.8, x + 4.3, 1.5, SOFT, "white", 1.0)
        say(c, x + 2.15, 1.15, ASK[k])
    say(c, 6.7, 0.3, "Which of the three cards tests which voice?", color=GREY)
