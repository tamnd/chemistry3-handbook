"""F3, Chapter 5, fig:bud-lab-wrong-line. Three lines with the number 500 on one jug; the heights for powders are examples."""

from _f3_05 import LATER, MEAN, READ

from chb.figlib import WIDE, figure, tint


@figure("f3-05-lab-wrong-line", size=(WIDE, 2.0), kind="apparatus",
        alt="A jug with three lines that all say 500. The lowest is for millilitres, and the water stands at it. Higher up is the line for 500 grams "
            "of sugar, and highest the line for 500 grams of flour.")
def lab_wrong_line(c):
    c.polygon([(0, 0), (6, 0), (6, 3.2), (0, 3.2)], color=None, fill=tint(READ, 0.6))
    c.path([(-0.7, 7.4), (0, 6.9), (0, 0), (6, 0), (6, 7.2)], width=1.1)
    c.path([(0, 5.4), (-1.7, 5.0), (-1.7, 1.6), (0, 1.2)], width=1.1)
    for y, words, colour in ((3.2, "500 mL: this one", READ), (3.8, "500 g of sugar", LATER), (5.4, "500 g of flour", MEAN)):
        c.segment((4.4, y), (6, y), color=colour, width=1.5)
        c.segment((6.1, y), (7.2, y + (0.55 if y == 3.8 else -0.25 if y == 3.2 else 0)), color=colour, width=0.6)
        c.text((7.4, y + (0.55 if y == 3.8 else -0.25 if y == 3.2 else 0)), words, pos="right", gap=0, color=colour)
