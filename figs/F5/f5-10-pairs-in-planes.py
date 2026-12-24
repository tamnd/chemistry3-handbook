"""F5, Chapter 10: pairs of numbers from a small wheel lie on lines."""

from _f5_10 import BAD, CHOSEN, FINE, STRUT, Dice, page, rule

from chb.figlib import FULL, figure


@figure("f5-10-pairs-in-planes", size=(FULL, 2.95), kind="graph",
        alt="Two squares with 256 points each. In the left one the points lie on five steep lines with wide empty strips between them. In the "
            "right one the points lie without any order, with thick and thin places.")
def pairs(c):
    page(c, FULL, 2.95)
    ring, back = rule(7, 5, 3, 256)
    assert len(ring) == 256 and back == 7
    small = [(a / 256, b / 256) for a, b in zip(ring, [*ring[1:], back], strict=True)]
    assert {(5 * a + 3) // 256 for a in ring} == {0, 1, 2, 3, 4}
    dice = Dice(10)
    good = [(dice.next(), dice.next()) for _ in range(256)]
    for x0, points, words, color in ((0.75, small, "wheel with 256 places, times 5, plus 3", BAD), (7.55, good, "dice of the library, seed 10", CHOSEN)):
        c.polygon([(x0, 1.35), (x0 + 5.6, 1.35), (x0 + 5.6, 6.95), (x0, 6.95)], color="ink", width=0.8, fill="#FBFCFD")
        for a, b in points:
            c.circle((x0 + 5.6 * a, 1.35 + 5.6 * b), 0.05, n=10, color=color, width=0.3, fill=color)
        c.text((x0 + 2.8, 0.95), STRUT + "the number", size=FINE)
        c.text((x0 + 2.8, 0.4), STRUT + words, size=FINE, color=color)
        c.text((x0 + 0.05, 7.2), STRUT + "the next number", size=FINE, pos="right", gap=0)
