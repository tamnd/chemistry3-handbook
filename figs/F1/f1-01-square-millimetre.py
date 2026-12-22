"""F1, Chapter 1, fig:uni-square-millimetre. One square centimetre, a tenth of it, and one square millimetre."""

from _f1_01 import NUMBER, UNIT

from chb.figlib import WIDE, figure, tint


@figure("f1-01-square-millimetre", size=(WIDE, 2.35), kind="drawing",
        alt="A square centimetre, drawn large, with ten by ten small squares. The top row of ten squares is coloured: it is a tenth of "
            "the square centimetre. One single square below is coloured dark: it is one square millimetre, a hundredth.")
def square_millimetre(c):
    c.fixed = 1.0
    s = 0.5
    c.polygon([(0, 9 * s), (10 * s, 9 * s), (10 * s, 10 * s), (0, 10 * s)], fill=tint(NUMBER, 0.65), color="none", width=0)
    c.polygon([(7 * s, 3 * s), (8 * s, 3 * s), (8 * s, 4 * s), (7 * s, 4 * s)], fill=UNIT, color="none", width=0)
    for k in range(11):
        c.segment((k * s, 0), (k * s, 10 * s), color="muted", width=0.5)
        c.segment((0, k * s), (10 * s, k * s), color="muted", width=0.5)
    c.polygon([(0, 0), (10 * s, 0), (10 * s, 10 * s), (0, 10 * s)], fill="none", color="ink", width=1.3)
    c.segment((5.1, 9.5 * s), (5.8, 9.5 * s), color=NUMBER, width=1.0)
    c.text((5.95, 9.5 * s), "a tenth of 1 cm²", pos="right", gap=0, color=NUMBER)
    c.segment((8 * s + 0.05, 3.5 * s), (5.8, 3.5 * s), color=UNIT, width=1.0)
    c.text((5.95, 3.5 * s), "1 mm², a hundredth", pos="right", gap=0, color=UNIT)
    c.text((2.5, -0.45), "1 cm = 10 mm", pos="center")
