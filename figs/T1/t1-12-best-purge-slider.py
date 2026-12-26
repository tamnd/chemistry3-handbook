"""T1, Chapter 12, Section 4. The two costs of the purge in dollars for 100 kmol of fresh gas, for one pair of prices. The moving picture
is interactive/cos-purge."""

from _t1 import page
from _t1_12 import GAS, PLANT, best, costs, dot, line, plot, words

from chb.figlib import FULL, figure

H, GAS_KMOL, PUMP = 3.2, 1.30, 13.0                               # dollars for 1 kmol of fresh gas; for 1000 kmol pumped once round
R = PUMP / 1000 / GAS_KMOL
assert round(R, 3) == 0.01


def dollars(argon):
    q, pump = costs(argon / 100, R)
    return GAS_KMOL * q, GAS_KMOL * pump


@figure("t1-12-best-purge-slider", size=(FULL, H), kind="graph",
        alt="Three curves in dollars for 100 kmol of fresh gas, against the percent of argon in the purge from 5 to 60. Gas costs 1.30 dollars for one kmol, and pumping 13 dollars for 1000 kmol. The lost gas falls, the pumping rises, and their sum is lowest, 10.2 dollars, at 33 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.4, 6.75), (0, 60), (0, 30), range(0, 61, 10), range(0, 31, 5), xlabel="argon in the purge, percent",
              ylabel="dollars for 100 kmol of fresh gas", grid=True)
    line(c, at, lambda a: dollars(a)[0], 4.3, 60, top=29, color=GAS, width=1.6)
    line(c, at, lambda a: dollars(a)[1], 4.3, 60, color=PLANT, width=1.6)
    line(c, at, lambda a: sum(dollars(a)), 4.8, 60, top=29.5, color="ink", width=2.2)
    a = 100 * best(R)
    p = at(a, sum(dollars(a)))
    c.segment(at(a, 0), p, color="muted", width=0.9)
    dot(c, p, r=0.12)
    words(c, p[0], p[1] + 0.45, "10.2 dollars at 33 percent", halo=True)
    words(c, *at(54, 15.0), "sum", halo=True)
    words(c, *at(54, 8.9), "pumping", colour=PLANT, halo=True)
    words(c, *at(54, 2.8), "lost gas", colour=GAS, halo=True)
    words(c, *at(39, 26.0), ["gas: 1.30 dollars for 1 kmol", "pumping: 13 dollars for 1000 kmol"], colour="mutedtext", halo=True)
