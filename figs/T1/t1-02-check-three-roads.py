"""T1, Chapter 2, Section 2, the check question. Four tasks, each with a start and an end."""

from _t1 import page, words
from _t1_02 import card

from chb.figlib import FULL, figure

H = 2.35
TASKS = (("a", "litres of milk per hour", "kg per hour"), ("b", "kg of water per hour", "moles per hour"),
         ("c", "moles of a gas per hour", "litres per hour"), ("d", "m³ of air per hour", "kg per hour"))


@figure("t1-02-check-three-roads", size=(FULL, H), kind="drawing",
        alt="Four tasks. a: from litres of milk per hour to kilograms per hour. b: from kilograms of water per hour to moles per hour. c: from moles of a gas per hour to litres per hour. d: from cubic metres of air per hour to kilograms per hour. On each arrow stands a question mark.")
def way(c):
    page(c, FULL, H)
    for k, (n, a, b) in enumerate(TASKS):
        y = 4.55 - 1.42 * k
        words(c, 0.5, y + 0.6, n, colour="mutedtext", size="large")
        card(c, 1.1, y, 6.1, y + 1.2)
        words(c, 3.6, y + 0.6, a)
        c.arrow((6.3, y + 0.6), (8.9, y + 0.6), width=1.2)
        words(c, 7.55, y + 0.93, "?")
        card(c, 9.1, y, 13.2, y + 1.2)
        words(c, 11.15, y + 0.6, b)
