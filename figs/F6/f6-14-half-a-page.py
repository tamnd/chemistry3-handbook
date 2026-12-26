"""F6, Chapter 14, fig:wim-half-page. The form for half a page: four lines for the writer, and the page for the readers."""

from _f6_14 import FULL, GREY, SOFT, SOURCE, WOOD, bold, box, figure, page, rect, say

LINES = (("claim", "one sentence that could be wrong"), ("date", "when, and where"), ("sources", "three that did not copy from each other"), ("gap", "what I have not found out"))


@figure("f6-14-half-a-page", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A form. The upper part has four lines: claim, one sentence that could be wrong; date, when and where; sources, three that did not copy from each other; gap, what I have not found out. The lower part is a frame with empty lines and the words: half a page for the readers.")
def form(c):
    page(c, FULL, 2.2)
    rect(c, 0.6, 0.15, 12.9, 5.45, WOOD, "white", 1.2)
    for k, (word, words) in enumerate(LINES):
        y = 5.0 - 0.6 * k
        say(c, 0.95, y, bold(word), pos="right", color=SOURCE)
        say(c, 2.6, y, words, pos="right", color=GREY)
        c.segment((2.6, y - 0.24), (12.5, y - 0.24), color=SOFT, width=0.8)
    box(c, 0.95, 0.4, 12.5, 2.7, GREY, "white", 1.1, "dashed")
    say(c, 1.2, 2.35, "half a page for the readers", pos="right", color=GREY)
    for k in range(4):
        c.segment((1.2, 1.9 - 0.36 * k), (12.2 if k < 3 else 7.5, 1.9 - 0.36 * k), color=SOFT, width=1.2)
    say(c, 7.7, 0.85, "the last sentence is the gap", pos="right", color=SOURCE)
