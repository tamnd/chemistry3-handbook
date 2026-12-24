"""T1, Chapter 2, Section 5. One task, four bases, and what comes before the table can begin."""

from _t1 import MASS, WATER, page, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 2.6
WAYS = (("100 mol", 0, "The table begins at once.", WATER), ("1 kg", 1, "First: how many moles is 1 kg?", MASS),
        ("1 m³", 1, "First: how warm is it, how pressed?", MASS), ("1 hour", 2, "First: how much comes in an hour?", MASS))


@figure("t1-02-basis-changes-the-sum", size=(FULL, H), kind="drawing",
        alt="At the top the task: a gas is given by moles, what does one mole of it weigh? Under it four ways with the same end, 8.83 grams per mole. With the basis 100 moles the table begins at once. With 1 kilogram you first ask how many moles that is. With 1 cubic metre you first ask how warm it is and how pressed. With 1 hour you first ask how much comes in an hour.")
def way(c):
    page(c, FULL, H)
    card(c, 0.3, 5.45, 13.15, 6.45)
    words(c, 6.73, 5.93, "Shares by moles are known. What does one mole of the gas weigh?")
    for k, (basis, extra, text, colour) in enumerate(WAYS):
        y = 4.7 - 1.15 * k
        c.rounded_rect(0.3, y - 0.4, 2.5, y + 0.4, 0.15, color=colour, width=1.4)
        words(c, 1.4, y, basis)
        if extra:
            card(c, 3.0, y - 0.4, 9.0, y + 0.4)
            words(c, 6.0, y, text)
            c.arrow((2.55, y), (2.98, y), width=1.0)
            c.arrow((9.05, y), (9.5, y), width=1.0)
        else:
            c.arrow((2.55, y), (9.5, y), color=colour, width=1.4)
            words(c, 6.0, y + 0.32, text)
        card(c, 9.55, y - 0.4, 11.0, y + 0.4, None, colour)
        words(c, 10.27, y, "table")
        c.arrow((11.05, y), (11.5, y), width=1.0)
        words(c, 12.35, y, "8.83 g")
    words(c, 6.73, 0.25, "The answer is the same each time.", colour="mutedtext")
