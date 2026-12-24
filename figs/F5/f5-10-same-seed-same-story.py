"""F5, Chapter 10: three sets of dice, two of them with the same seed."""

from _f5_10 import CHOSEN, LOST, MINUTE, Dice, Frame, page, says, steps

from chb.figlib import FULL, figure


@figure("f5-10-same-seed-same-story", size=(FULL, 2.6), kind="graph",
        alt="The number of copies left, from 30 at the start, over sixty minutes. Two runs with the seed 10 lie on one another, a wide pale line and "
            "a thin line in it, and end with one copy. The run with the seed 11, dashed, takes another way and ends with none.")
def same(c):
    page(c, FULL, 2.6)
    f = Frame(c, (1.0, 1.05, 13.2, 5.9), (0, 60), (0, 31), range(0, 61, 10), (0, 10, 20, 30), xlabel="minutes", ylabel="copies left")
    one, two, other = (steps(30, 60, MINUTE, Dice(s)) for s in (10, 10, 11))
    assert one == two and one[::10] == [30, 14, 8, 5, 2, 2, 1] and other[::10] == [30, 14, 5, 3, 1, 1, 0]
    f.stairs(one, color="#A9BCE8", width=5.5)
    f.stairs(two, color=CHOSEN, width=1.3)
    f.stairs(other, color=LOST, width=1.5, dash="dashed")
    for y, words, color in ((5.0, "seed 10, first run: the wide pale line", "#5B78C7"), (4.45, "seed 10, second run: the thin line in it", CHOSEN),
                            (3.9, "seed 11: the dashed line", LOST)):
        says(c, 6.2, y, words, color=color)
