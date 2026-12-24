"""F6, Chapter 2, fig:alc-error. Two boxes for people, and what one man did: it goes through the wall."""

from _f6_02 import FULL, GREY, SLIP, SOURCE, card, figure, page, say

DONE = ("describes a tube with care", "asks who said it first", "is cross with other makers", "dreams of a man of copper", "believes in dyes for metals")


@figure("f6-02-error-two-boxes", size=(FULL, 2.35), aspect="auto", kind="story",
        alt="Left two boxes with a wall between them, chemists who are right and alchemists who are mad. Right a list of what Zosimos did: he describes a tube with care, asks who said it first, is cross with other makers, "
            "dreams of a man of copper, believes in dyes for metals. A bracket round the whole list goes through the wall.")
def boxes(c):
    page(c, FULL, 2.35)
    for y, name, colour in ((3.05, ["chemists,", "who are right"], SOURCE), (0.3, ["alchemists,", "who are mad"], SLIP)):
        card(c, 0.1, y, 3.9, y + 2.5, colour, 0.92, 1.3)
        say(c, 2.0, y + 1.45, name, color=colour)
    c.segment((0.1, 2.92), (12.9, 2.92), color=GREY, width=1.4, dash="dashed")
    say(c, 12.95, 3.12, "the wall", pos="left", color=GREY, size="scriptsize")
    card(c, 4.9, 0.3, 11.2, 5.55, "#0F6868", 0.94, 1.6)
    say(c, 8.05, 5.1, r"\textbf{one man, Zosimos}", color="#0F6868")
    for k, words in enumerate(DONE):
        y = 4.35 - 0.8 * k - (0.3 if k > 1 else 0)
        c.circle((5.3, y), 0.07, color="#0F6868", fill="#0F6868", width=0.3)
        say(c, 5.55, y, words, pos="right")
