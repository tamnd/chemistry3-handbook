"""P3, Chapter 13, fig:sqz-haber-and-1909. Five dates from the first question to our time."""

from _p3_13 import GOLD, LEAF, SKY, dot, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
MARKS = ((1.6, "1904", ("Haber begins", "with the balance"), 1, SKY), (4.0, "1908", ("he goes on with", "le Rossignol, 200 atm"), -1, SKY),
         (6.4, "1909", ("his experimental", "convertor"), 1, SKY), (8.8, "1911", ("a convertor with a lining", "tube, in Bosch's works"), -1, LEAF),
         (11.7, "2008", ("48 of 100 people,", "an estimate"), 1, GOLD))


@figure("p3-13-haber-and-1909", size=(FULL, 2.7), kind="story",
        alt="A line of time with five marks. 1904: Haber begins with the balance. 1908: he goes on with le Rossignol at 200 "
            "atmospheres. 1909: his experimental convertor. 1911: the first convertor of the works with a lining tube. 2008: "
            "an estimate says that 48 of 100 people eat food grown with nitrogen from this process.")
def haber_and_1909(c):
    page(c, FULL, 2.7)
    c.segment((0.4, 3.4), (9.9, 3.4), width=1.4)
    c.segment((9.9, 3.4), (10.6, 3.4), width=1.4, dash="dotted")
    c.arrow((10.6, 3.4), (13.1, 3.4), width=1.4)
    for x, year, text, side, colour in MARKS:
        c.segment((x, 3.4), (x, 3.4 + 0.75 * side), color=colour, width=1.2)
        dot(c, (x, 3.4), colour, r=0.14)
        words(c, (x, 3.4 + 1.1 * side), year, size="large", color=colour)
        for j, t in enumerate(text):
            words(c, (x, 3.4 + (2.3 - 0.52 * j if side > 0 else -1.75 - 0.52 * j)), t)
