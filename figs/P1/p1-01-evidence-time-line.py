"""P1, Chapter 1, fig:ato-time-line. The evidence of the chapter in the order of time."""

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure

STEPS = (("1774", ("Franklin: oil", "on a pond"), ("a film of", "2 to 3 nm")),
         ("1808", ("Dalton: small", "whole numbers"), ("portions of", "fixed mass")),
         ("1811", ("Avogadro: equal", "volumes of gas"), ("equal numbers", "of molecules")),
         ("1827", ("Brown: grains", "never rest"), ("something", "kicks them")),
         ("1909", ("Perrin: grains", "at each height"), ("how many are", "in a mole")),
         ("1981", ("a needle feels", "single atoms"), ("where each", "one stands")),
         ("2019", ("the number", "is fixed"), ("a mole is", "a count")))


@figure("p1-01-evidence-time-line", size=(FULL, 2.4), kind="story",
        alt="A line with seven dates. 1774 Franklin, oil on a pond, a film of 2 to 3 nm. 1808 Dalton, small whole numbers, "
            "portions of fixed mass. 1811 Avogadro, equal volumes of gas, equal numbers of molecules. 1827 Brown, grains never "
            "rest, something kicks them. 1909 Perrin, grains at each height, how many are in a mole. 1981 a needle feels "
            "single atoms, where each one stands. 2019 the number is fixed, a mole is a count.")
def time_line(c):
    d = 1.93
    c.arrow((-0.9, 0), (6 * d + 1.0, 0), width=1.2)
    for i, (year, found, told) in enumerate(STEPS):
        x = i * d
        up = 1.35 if i % 2 else 0.45
        c.segment((x, 0), (x, up + 0.05), color="muted", width=0.6)
        c.circle((x, 0), 0.1, fill=GRAIN, color=GRAIN)
        c.text((x, up + 1.15), year)
        c.text((x, up + 0.75), found[0])
        c.text((x, up + 0.35), found[1])
        low = -1.35 if i % 2 else -0.45
        c.segment((x, 0), (x, low - 0.0), color="muted", width=0.6)
        c.text((x, low - 0.3), told[0], color=MARK)
        c.text((x, low - 0.7), told[1], color=MARK)
