"""P1, Chapter 10, fig:lew-odd-electron. NO, NO2 and the pair of two NO2, with every electron counted."""

from _p1_10 import S, V, Dots, draw

from chb.figlib import FULL, figure

NO = Dots([("N", 0, 0), ("O", 1, 0)], {(0, 1): 2}, [3, 4])
NO2 = Dots([("N", 0, 0), ("O", -V, -S), ("O", V, -S)], {(0, 1): 2, (0, 2): 1}, [1, 4, 6])
N2O4 = Dots([("N", 0, 0), ("N", 1.1, 0), ("O", -S, V), ("O", -S, -V), ("O", 1.1 + S, V), ("O", 1.1 + S, -V)],
            {(0, 1): 1, (0, 2): 2, (0, 3): 1, (1, 4): 1, (1, 5): 2}, [0, 0, 4, 6, 6, 4])
assert NO.electrons == 11 and NO2.electrons == 17 and N2O4.electrons == 34 and N2O4.full
assert NO.around(0) == NO2.around(0) == 7 and NO.charges == [0, 0] and NO2.charges == [1, 0, -1] and sum(N2O4.charges) == 0


@figure("p1-10-odd-electron", size=(FULL, 1.9), kind="structure",
        alt="Nitrogen monoxide with a double bond: nitrogen has one lone pair and one single dot, 11 electrons. Nitrogen dioxide: "
            "nitrogen in the middle with a single dot, 17 electrons. Two of them join: a bond between the two nitrogen "
            "atoms, 34 electrons, and no single dot is left.")
def odd(c):
    c.fixed = 1.0
    draw(c, NO, (0.6, 0))
    at = draw(c, NO2, (4.3, 0.2), angles={0: [90, 20], 1: [150, 270], 2: [300, 30, 210, 75]})
    c.arrow((6.2, 0), (7.2, 0), width=1.4)
    draw(c, N2O4, (8.9, 0), bond=0.95, angles={0: [180], 1: [0], 2: [60, 180], 3: [180, 270, 0, 225], 4: [0, 90, 180, 45], 5: [0, 240]})
    for x, w in ((1.05, "NO: 11 electrons"), (4.3, "17 electrons"), (9.4, "two of them: 34 electrons")):
        c.text((x, -1.5), w, pos="center")
    c.text((4.3, 0.95), "one dot", pos="center", size="footnotesize")
