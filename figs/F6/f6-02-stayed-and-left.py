"""F6, Chapter 2, fig:alc-shards. Four threads go on into chemistry, and two end."""

from _f6_02 import FULL, GREY, SLIP, TODAY, W, card, figure, page, say

ROWS = (("vessels and furnaces", "Boyle and Lavoisier buy them ready-made"), ("sorting by what a thing does", "metals, salts, acids"), ("trying again", "ten trials, and the range between them"),
        ("substances", "first made or first described here"), ("the goal: gold from lead", ""), ("the secret", ""))


@figure("f6-02-stayed-and-left", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="Six threads run from left to right. Four go through to chemistry: vessels and furnaces, sorting by what a thing does, trying again, and substances. Two end in the middle with a cross: "
            "the goal, gold from lead, and the secret.")
def threads(c):
    page(c, FULL, 2.55)
    say(c, 0.1, 6.15, "in this chapter", pos="right", color=GREY)
    say(c, 7.6, 6.15, "later", pos="right", color=GREY)
    for k, (old, new) in enumerate(ROWS):
        y = 5.4 - 0.98 * k
        colour = TODAY if new else SLIP
        card(c, 0.1, y - 0.36, 4.9, y + 0.36, colour, 0.92)
        say(c, 0.3, y, old, pos="right")
        if new:
            c.segment((4.95, y), (7.45, y), color=colour, width=1.8, arrow="->")
            card(c, 7.5, y - 0.36, W - 0.05, y + 0.36, colour, 0.96)
            say(c, 7.7, y, new, pos="right")
        else:
            c.segment((4.95, y), (6.0, y), color=colour, width=1.8)
            for s in (1, -1):
                c.segment((5.9, y - 0.16 * s), (6.2, y + 0.16 * s), color=colour, width=1.8)
            say(c, 6.5, y, "fades away slowly" if k == 4 else "ends when people print what they do", pos="right", color=colour)
