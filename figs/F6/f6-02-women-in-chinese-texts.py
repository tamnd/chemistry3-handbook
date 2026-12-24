"""F6, Chapter 2, fig:alc-women. The wife of Cheng Wei (Ge Hong after Huan Tan) and Geng Xiansheng (Wu Shu, Ma Ling)."""

from _f6_02 import FULL, GREY, SLIP, SOURCE, W, card, figure, page, say

ROWS = (("The wife of Cheng Wei", ["Han dynasty; her own", "name is not given"], "turns something into silver", ["Ge Hong (283 to 343) has it from Huan Tan,", "some three hundred years before him"], "the silver was not silver, or it is a story"),
        ("Geng Xiansheng", ["about 950, called", "to a palace"], "turns snow into silver", ["Wu Shu asked somebody who had been there;", "Ma Ling tells of gold and not of silver"], "the reports differ, and Ma Ling doubts them"))


@figure("f6-02-women-in-chinese-texts", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Two rows. The wife of Cheng Wei, Han dynasty, her own name not given: told by Ge Hong after Huan Tan, some three hundred years before him. Geng Xiansheng, about 950, called to a palace: told by Wu Shu, "
            "who asked somebody who had been there, and by Ma Ling, who tells of gold and doubts it.")
def women(c):
    page(c, FULL, 2.75)
    for k, (name, life, act, told, doubt) in enumerate(ROWS):
        y = 3.6 - 3.45 * k
        card(c, 0.1, y, 4.5, y + 3.2, SOURCE, 0.92)
        say(c, 2.3, y + 2.75, r"\textbf{" + name + "}", color=SOURCE)
        say(c, 2.3, y + 2.1, life)
        say(c, 2.3, y + 0.85, act)
        c.segment((4.55, y + 1.6), (5.25, y + 1.6), color=GREY, width=1.2, arrow="->")
        card(c, 5.3, y, W - 0.05, y + 3.2, GREY, 0.96)
        say(c, 5.55, y + 2.75, "who tells it", pos="right", color=GREY)
        say(c, 5.55, y + 2.25, told, pos="right")
        say(c, 5.55, y + 1.1, "the doubt", pos="right", color=SLIP)
        say(c, 5.55, y + 0.6, doubt, pos="right")
