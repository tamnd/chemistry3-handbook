"""Q2, Chapter 3, fig:bas-one-more. The rule for work as a small loop."""
from _q2_03 import BAD, FULL, GOOD, HYBRID, INK, STRUT, box, figure, page


@figure("q2-03-rule-of-one-more-rung", size=(FULL, 1.75), kind="drawing",
        alt="A chain of boxes. Compute your number on one rung. Go one rung higher in the same family. Does the number move by less than you can bear? Yes: write down the number and the change. No: back to one rung higher.")
def rule(c):
    page(c, FULL, 1.75)
    box(c, 0.1, 1.9, 3.1, 3.7, "compute the", "number that", "you need", color=HYBRID)
    box(c, 3.9, 1.9, 6.7, 3.7, "one rung", "higher, the", "same family", color=HYBRID)
    box(c, 7.5, 1.9, 10.3, 3.7, "how far did", "your number", "move?", color=INK)
    box(c, 11.0, 1.9, 13.35, 3.7, "write down", "number and", "change", color=GOOD)
    for x0, x1 in ((3.1, 3.9), (6.7, 7.5)):
        c.arrow((x0, 2.8), (x1, 2.8), color="muted", width=1.2)
    c.arrow((10.3, 2.8), (11.0, 2.8), color=GOOD, width=1.6)
    c.text((10.65, 4.1), STRUT + "less than you can bear", color=GOOD)
    c.path([(8.9, 1.9), (8.9, 1.1), (5.3, 1.1), (5.3, 1.9)], color=BAD, width=1.4, arrow="->")
    c.text((7.1, 0.6), STRUT + "too far: climb again", color=BAD)
