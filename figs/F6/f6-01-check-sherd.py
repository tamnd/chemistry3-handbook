"""F6, Chapter 1, fig:fcm-check-sherd. Two sherds with two signs each, filled or empty. Invented for the check."""

from _f6_01 import CLAY, FULL, GREY, INK, figure, lump, page, say

SIGNS = ("OH groups have begun to leave", "the mica has changed")
RANGE = ("this begins at about 350 °C", "this begins at about 850 °C")


@figure("f6-01-check-sherd", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table. Sign one, OH groups have begun to leave, begins at about 350 degrees: filled box for sherd A, filled box for sherd B. Sign two, the mica has "
            "changed, begins at about 850 degrees: empty box for sherd A, filled box for sherd B.")
def check(c):
    page(c, FULL, 1.75)
    for x, name, seed in ((9.7, "A", 5), (12.0, "B", 9)):
        lump(c, x, 3.55, 0.75, CLAY, seed=seed, k=0.45)
        say(c, x, 3.55, name, size="small")
    for k, (words, when) in enumerate(zip(SIGNS, RANGE, strict=True)):
        y = 1.9 - 1.25 * k
        c.segment((0.1, y + 0.62), (13.35, y + 0.62), color="light", width=0.8)
        say(c, 0.2, y + 0.2, words, pos="right")
        say(c, 0.2, y - 0.24, when, pos="right", color=GREY)
        for x, there in ((9.7, k == 0), (12.0, True)):
            c.polygon([(x - 0.24, y - 0.24), (x + 0.24, y - 0.24), (x + 0.24, y + 0.24), (x - 0.24, y + 0.24)], color=INK, width=1.2, fill=INK if there else "white")
