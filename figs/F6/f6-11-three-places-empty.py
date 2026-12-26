"""F6, Chapter 11, fig:irb-roll-call. The places from 13 to 79 after the paper of 1914."""

from _f6_11 import FULL, GREY, K, L, SLIP, SOURCE, bold, figure, page, rect, say, tint

EMPTY = (43, 61, 75)
STEP = 13.3 / 17


@figure("f6-11-three-places-empty", size=(FULL, 2.0), aspect="auto", kind="periodic-table",
        alt="Four rows of squares with the numbers from 13 to 79. Blue squares are the places whose line was measured, light squares are known elements without a line in the tables, and three squares with an orange edge are empty: 43, 61 and 75.")
def places(c):
    page(c, FULL, 2.0)
    for n in range(13, 80):
        i, j = (n - 13) % 17, (n - 13) // 17
        x, y = 0.1 + i * STEP, 4.2 - j * 0.98
        if n in EMPTY:
            rect(c, x + 0.03, y + 0.03, x + STEP - 0.05, y + 0.85, SLIP, "white", 2.2)
        elif n in K or n in L:
            rect(c, x + 0.03, y + 0.03, x + STEP - 0.05, y + 0.85, SOURCE, SOURCE, 0.8)
        else:
            rect(c, x + 0.03, y + 0.03, x + STEP - 0.05, y + 0.85, GREY, "#EEF1F5", 0.8)
        say(c, x + STEP / 2, y + 0.44, bold(str(n)) if n in EMPTY else str(n), color=SLIP if n in EMPTY else "white" if n in K or n in L else GREY)
    for x, edge, fill, words in ((0.2, SOURCE, SOURCE, "a line was measured"), (4.6, GREY, "#EEF1F5", "known, no line in the tables"), (10.2, SLIP, "white", "nobody answers")):
        rect(c, x, 0.2, x + 0.35, 0.55, edge, fill, 1.0 if edge != SLIP else 2.0)
        say(c, x + 0.5, 0.38, words, pos="right")
