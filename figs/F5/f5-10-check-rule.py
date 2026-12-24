"""F5, Chapter 10, for a question: a wheel with eight places, and the start at 3."""

from _f5_10 import CHOSEN, FINE, STRUT, page, wheel

from chb.figlib import WIDE, figure


@figure("f5-10-check-rule", size=(WIDE, 2.0), kind="drawing",
        alt="A ring with the numbers 0 to 7. The 3 has a circle, and the word start stands beside the ring. The rule is written next to it: times 5, plus 1, keep the "
            "rest of the division by 8. No step is drawn.")
def check(c):
    page(c, WIDE, 2.0)
    at = wheel(c, 2.6, 2.54, 1.85, 8)
    c.circle(at(3), 0.42, color=CHOSEN, width=1.8)
    x, y = at(3)
    c.arrow((x + 1.55, y - 0.35), (x + 0.5, y - 0.08), color=CHOSEN, width=1.2)
    c.text((x + 1.65, y - 0.38), STRUT + "start", color=CHOSEN, pos="right", gap=0, size=FINE)
    c.text((8.0, 3.2), STRUT + "times 5,")
    c.text((8.0, 2.65), STRUT + "plus 1,")
    c.text((8.0, 2.1), STRUT + "rest of the division by 8")
