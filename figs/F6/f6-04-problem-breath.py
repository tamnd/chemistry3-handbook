"""F6, Chapter 4, fig:phg-breath. A candle and a mouse under a glass, in two rows for two languages, without arrows."""

from _f6_04 import FULL, GREY, SOURCE, W, WOOD, bell, box, candle, figure, mouse, page, say, tint


@figure("f6-04-problem-breath", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Two rows with two glass bells each. In the left bell stands a burning candle, in the right bell sits a mouse. Beside "
            "the upper row stands 1750, beside the lower row stands today. There are no arrows.")
def problem_breath(c):
    page(c, FULL, 3.2)
    for y, year, words in ((4.35, "1750", ["the language", "of phlogiston"]), (0.35, "today", ["the language", "of oxygen"])):
        box(c, 0.1, y - 0.2, W - 0.1, y + 3.55, tint(GREY, 0.96), None)
        say(c, 0.35, y + 2.4, rf"\textbf{{{year}}}", pos="right", size="large", color=SOURCE)
        say(c, 0.35, y + 1.75, words, pos="right", lead=0.45)
        c.segment((3.2, y), (W - 0.4, y), color=WOOD, width=1.8)
        bell(c, 3.9, 7.3, y + 0.02, 3.05)
        bell(c, 8.9, 12.3, y + 0.02, 3.05)
        candle(c, 5.6, y + 0.03, 1.0, 0.36, f=0.66)
        mouse(c, 10.65, y + 0.04, 1.05)
