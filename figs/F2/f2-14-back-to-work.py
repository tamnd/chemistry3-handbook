"""F2, Chapter 14, fig:emg-back. The group on the next morning, with three questions."""

from _f2_01 import flask
from _f2_14 import CLOTH, GOOD, STEEL, WOOD, bubble, person, table, tint, words

from chb.figlib import FULL, figure

DOWN = [(-0.12, 0.7), (-0.17, 0.56), (-0.08, 0.47)]
DOWN2 = [(0.12, 0.7), (0.17, 0.56), (0.08, 0.47)]


@figure("f2-14-back-to-work", size=(FULL, 2.45), kind="drawing",
        alt="Four people behind a table in the morning. On the table lies one page. Three speech bubbles ask: How are the people? What is repaired, and what is not? Who does not know about it yet? On the wall behind them is a shelf with three bottles and free space.")
def morning(c):
    c.view(0, 13.4, 0, 6.19)
    c.segment((0.1, 0.35), (13.3, 0.35), width=0.9)
    # the shelf on the wall
    c.polygon([(10.4, 3.3), (13.1, 3.3), (13.1, 3.44), (10.4, 3.44)], fill=tint(WOOD, 0.3), width=0.8)
    for x in (10.75, 11.25, 11.75):
        flask(c, x, 3.44, 0.36, 0.95, fill=0.5, label="~")
    words(c, 11.75, 2.95, "the shelf is free", color=GOOD)
    for x, h, k in ((1.6, 3.15, 0), (4.0, 3.0, 1), (6.4, 3.2, 3), (8.7, 3.05, 2)):
        person(c, x, 0.45, h, cloth=CLOTH[k], arms=[DOWN, DOWN2])
    table(c, 0.5, 9.8, 1.85, floor=0.35)
    c.polygon([(4.7, 1.87), (5.75, 1.87), (5.95, 2.0), (4.9, 2.0)], fill="white", color=STEEL, width=0.9)
    for x, w, lines, tip in ((1.75, 2.9, ["How are", "the people?"], (1.6, 3.85)), (5.15, 3.3, ["What is repaired,", "and what is not?"], (4.3, 3.7)), (8.75, 3.2, ["Who does not know", "about it yet?"], (8.7, 3.75))):
        bubble(c, x, 5.2, w, 1.15, lines, tip)
