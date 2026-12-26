"""F6, Chapter 14, fig:wim-your-page. An empty page for a person whom the reader looks up."""

from _f6_14 import CREAM, FULL, GREY, SOURCE, WOOD, bold, figure, page, rect, say

LINES = ("name", "what this person did", "when, and where", "source 1", "source 2", "source 3", "what I do not know")


@figure("f6-14-your-page", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="An empty page. On the left is an empty dashed frame. On the right are seven empty lines: name, what this person did, when and where, source 1, source 2, source 3, what I do not know.")
def yours(c):
    page(c, FULL, 2.3)
    rect(c, 0.4, 0.15, 13.1, 5.7, WOOD, CREAM, 1.2)
    rect(c, 0.9, 1.35, 4.5, 5.2, GREY, "white", 1.4, dash="dashed")
    say(c, 2.7, 0.95, ["a picture that you may use,", "or a thing"], color=GREY)
    for k, w in enumerate(LINES):
        y = 5.05 - 0.7 * k
        say(c, 5.0, y, bold(w), pos="right", color=SOURCE if k == 6 else GREY)
        c.segment((8.5, y - 0.18), (12.7, y - 0.18), color=GREY, width=0.9)
