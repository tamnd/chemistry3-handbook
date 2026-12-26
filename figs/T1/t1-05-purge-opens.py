"""T1, Chapter 5, Section 4. Argon before the reactor, round by round: without a purge, and with one that takes 1 part of 40."""

from _t1 import BACK, GONE, GREY, ROUND, arrow, page, words
from _t1_05 import plot

from chb.figlib import FULL, figure

H = 3.1
END = 40


def held(n):
    return END * (1 - (1 - 1 / END) ** n)


step = 0.0
for _ in range(120):                                                     # the same number, one round after the other: 1 mol comes in, 39 of 40 parts stay
    step = step * (1 - 1 / END) + 1
assert abs(step - held(120)) < 1e-9 and round(held(120)) == 38 and round(held(40)) == 25


@figure("t1-05-purge-opens", size=(FULL, H), kind="graph",
        alt="Argon before the reactor against the rounds, 0 to 160. Without a purge a straight line goes up by 1 mol in each round and leaves the graph at 80 mol. With a purge of 1 part of 40 the curve starts along the same line, bends, has 25 mol after 40 rounds and comes to rest at 40 mol, a dashed line.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.15, 12.7, 6.7), (0, 160), (0, 80), range(0, 161, 20), (0, 20, 40, 60, 80), "rounds", "argon before the reactor, mol", grid=True)
    c.path([at(0, END), at(160, END)], color=GREY, width=1.2, dash="dashed", layer=BACK)
    c.path([at(0, 0), at(80, 80)], color=GONE, width=2.4)
    c.path([at(n, held(n)) for n in range(161)], color=ROUND, width=2.6)
    words(c, *at(77, 73), "without a purge: no end", pos="right", colour=GONE)
    words(c, *at(100, 30.5), "with a purge of 1 part of 40", pos="right", gap=0, colour=ROUND)
    c.circle(at(40, held(40)), 0.09, color=ROUND, fill=ROUND)
    words(c, at(42, 0)[0], at(0, 15)[1], "25 mol after 40 rounds", pos="right", gap=0)
    words(c, at(158, 0)[0], at(0, 46)[1], "at rest: 40 mol, 1 mol in, 1 mol out", pos="left", gap=0)
    p = at(11, 0)[0]
    arrow(c, [(p, at(0, 45)[1]), (at(9, 0)[0], at(0, 12)[1])], colour="ink", width=0.8)
    words(c, at(3, 0)[0], at(0, 49)[1], "at first nearly one line", pos="right", gap=0)
