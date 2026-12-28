"""T4, Chapter 5: the nitrogen balance of an acid plant"""

from _t4_05 import arrow, dotted_box, ENERGY, figure, FULL, GONE, MASS, page, says, unit, words

H = 2.95


@figure("t4-05-problem-tail-gas", size=(FULL, H), kind="apparatus",
        alt="A line of account around the net and the tower of an acid plant. 1000 kg of nitrogen go in as ammonia. 950 leave in the acid. In the tail gas are 12 kg of nitrogen as nitrous oxide, 3 as nitrogen oxides, and an unknown amount as nitrogen.")
def f(c):
    page(c, FULL, H)
    dotted_box(c, 3.9, 1.5, 9.4, 5.6)
    net = unit(c, 5.2, 3.6, "net", 1.7, 1.0, ENERGY, True)
    tow = unit(c, 8.0, 3.6, "tower", 1.7, 1.0)
    arrow(c, [(1.9, 3.6), (4.3, 3.6)])
    arrow(c, [(6.1, 3.6), (7.1, 3.6)])
    words(c, 0.3, 4.4, ["nitrogen in ammonia:", "1000 kg"], pos="right", colour=MASS)
    arrow(c, [(8.9, 3.6), (10.6, 3.6)])
    words(c, 10.75, 3.6, ["in the acid:", "950 kg"], pos="right", colour=MASS)
    arrow(c, [(8.0, 4.15), (8.0, 6.3)], "gone")
    words(c, 8.3, 6.75, [r"tail gas, as nitrogen: $\mathrm{N_2O}$ 12 kg,", r"$\mathrm{NO}$ and $\mathrm{NO_2}$ 3 kg, $\mathrm{N_2}$ ? kg"], colour=GONE)
    says(c, 13.4, 0.5, "invented for the problem")
