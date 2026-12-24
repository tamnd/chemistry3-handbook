"""F6, Chapter 2, fig:alc-price. Gold from a furnace, 3 g a day, and from pupils, 30 g every five days. Invented."""

from _f6_02 import FULL, SLIP, SOURCE, curve, figure, page, plane, say


@figure("f6-02-problem-price", size=(FULL * 0.85, 2.7), aspect="auto", kind="graph",
        alt="Gold in grams against days, from 0 to 20. A straight line for the furnace rises to 60 g. Steps for the pupils rise by 30 g every five days, to 120 g on day 20.")
def price(c):
    page(c, FULL * 0.85, 2.7)
    at = plane(c, (1.1, 1.25, 8.4, 6.1), (0, 20), (0, 120), (0, 5, 10, 15, 20), (0, 30, 60, 90, 120), "days", "gold in g")
    assert (4 - 1) * 10 == 30
    curve(c, [at(0, 0), at(20, 60)], SOURCE, 2.0)
    steps = [at(0, 0)]
    for k in range(1, 5):
        steps += [at(5 * k, 30 * (k - 1)), at(5 * k, 30 * k)]
    curve(c, steps, SLIP, 2.0)
    say(c, 8.6, at(0, 114)[1], ["a new pupil", "every five days"], pos="right", color=SLIP)
    say(c, 8.6, at(0, 63)[1], ["he stays at", "his furnace"], pos="right", color=SOURCE)
