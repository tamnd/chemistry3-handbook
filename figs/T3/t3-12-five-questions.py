"""T3, Chapter 12, fig:gwr-five-questions. An invented label with an answer to each of the five questions."""

from _t3 import MASS, ROUND, arrow, page, tint, words

from chb.figlib import FULL, figure


@figure("t3-12-five-questions", size=(FULL, 2.8), kind="drawing",
        alt="On the left a label with five lines: bottle and cap; 18 g of plastic, in 2025 20 g; filled from March 2026 on; weighed "
            "by a laboratory, report 3; drink and transport are not counted. An arrow leads from each line to one question on the "
            "right: What? Compared with what? Where and when? Who says so? What is not said?")
def views(c):
    page(c, FULL, 2.8)
    c.rounded_rect(0.3, 0.6, 6.6, 6.6, 0.2, color=MASS, width=1.5, fill=tint(MASS, 0.93))
    for k, (line, q) in enumerate((("Bottle and cap:", "What?"), ("18 g of plastic. In 2025: 20 g.", "Compared with what?"), ("Filled from March 2026 on.", "Where, and when?"), ("Weighed by a laboratory, report 3.", "Who says so?"), ("Drink and transport not counted.", "What is not said?"))):
        y = 5.9 - 1.15 * k
        words(c, 0.6, y, line, pos="right")
        arrow(c, [(6.75, y), (8.6, y)], colour=ROUND)
        words(c, 8.85, y, f"{k + 1}. {q}", pos="right", colour=ROUND)
