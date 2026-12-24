"""F5, Chapter 10: the same run printed in two ways."""

from _f5_10 import BAD, FINE, GOOD, STRUT, Dice, page, says

from chb.figlib import FULL, figure


@figure("f5-10-answer-with-scatter", size=(FULL, 2.2), kind="drawing",
        alt="Two slips of paper with the same result. The upper one says pi equals 3.1700000. Its last five digits are marked as noise. The lower one "
            "says pi equals 3.17 plus or minus 0.04, from 1600 points with the seed 10, and its four parts are named: number, scatter, trials, seed.")
def answer(c):
    page(c, FULL, 2.2)
    dice = Dice(10)
    hits = sum(dice.next()**2 + dice.next()**2 < 1 for _ in range(1600))
    assert hits / 400 == 3.17
    c.polygon([(0.3, 3.3), (8.2, 3.3), (8.2, 5.2), (0.3, 5.2)], color=BAD, width=1.1, fill="white")
    c.label((0.7, 4.25), r"\pi = 3.17", pos="right", gap=0, size="Large")
    c.label((3.08, 4.25), r"00000", pos="right", gap=0, size="Large", color=BAD)
    c.path([(3.05, 3.85), (3.05, 3.72), (4.32, 3.72), (4.32, 3.85)], color=BAD, width=1.1)
    says(c, 4.75, 4.1, "five digits of noise", color=BAD)
    says(c, 8.6, 4.45, ["Nobody can check it,", "or see how far to trust it."], color=BAD)
    c.polygon([(0.3, 0.5), (13.15, 0.5), (13.15, 2.75), (0.3, 2.75)], color=GOOD, width=1.1, fill="white")
    c.label((0.7, 2.0), r"\pi = 3.17", pos="right", gap=0, size="Large")
    c.label((3.6, 2.0), r"\pm\, 0.04", pos="right", gap=0, size="Large")
    c.text((6.6, 2.0), STRUT + "(1600 points,", size="large", pos="right", gap=0)
    c.text((10.35, 2.0), STRUT + "seed 10)", size="large", pos="right", gap=0)
    for x, words in ((2.0, "number"), (4.4, "scatter"), (8.0, "trials"), (11.2, "seed")):
        c.text((x, 1.0), STRUT + words, size=FINE, color=GOOD)
        c.segment((x, 1.25), (x, 1.6), color=GOOD, width=0.9)
