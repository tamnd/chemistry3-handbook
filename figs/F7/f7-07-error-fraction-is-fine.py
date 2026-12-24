"""F7, Chapter 7, fig:apt-error-round. Two ways to go on after a result with a fraction."""

from _f7_07 import DARK, RIGHT, WRONG, apart, cross, hook, page, square, tint

from chb.figlib import FULL, figure


@figure("f7-07-error-fraction-is-fine", size=(FULL, 1.9), kind="drawing",
        alt="From the sum (12 + 0 + 2) / 6 = 2.33 two arrows lead on. The upper one goes to: it is about 2, with a red cross. The lower one goes to: the three mirrors were counted once, and then to (12 + 0 + 6) / 6 = 3, with a green hook.")
def ways(c):
    page(c, FULL, 1.9)
    wrong, good = apart("C3v", (12, 0, 2), weigh=False)[0], apart("C3v", (12, 0, 2))[0]
    assert round(float(wrong), 2) == 2.33 and good == 3
    square(c, (0.15, 1.6), (3.95, 3.2), color=DARK, fill="white", width=1.1)
    c.label((2.05, 2.4), r"\frac{12+0+2}{6} = 2.33", pos="center")
    c.arrow((4.05, 2.7), (4.95, 3.6), color=WRONG, width=1.6)
    c.arrow((4.05, 2.1), (4.95, 1.2), color=RIGHT, width=1.6)
    square(c, (5.05, 3.05), (8.55, 4.35), color=WRONG, fill=tint(WRONG, 0.9), width=1.1)
    c.text((6.8, 3.7), "It is about 2.")
    cross(c, (9.15, 3.7), 0.22)
    square(c, (5.05, 0.4), (8.55, 1.9), color=RIGHT, fill=tint(RIGHT, 0.9), width=1.1)
    c.text((6.8, 1.42), "Three mirrors were")
    c.text((6.8, 0.88), "counted as one.")
    c.arrow((8.65, 1.15), (9.3, 1.15), color=RIGHT, width=1.6)
    c.label((10.95, 1.15), r"\frac{12+0+6}{6} = 3", pos="center")
    hook(c, (12.95, 1.15), 0.24)
