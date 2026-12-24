"""P6, Chapter 2, fig:bol-problem-one-player. One player at 40 moments, and three sets of bars."""

from _p6_02 import FULL, MARK, WAY, bars, page, pl, play, words

from chb.figlib import figure


@figure("p6-02-problem-one-player", size=(FULL, 2.8), kind="graph",
        alt="On the left a jagged line of 40 moments: 1, 0, 1, 1, 0, 0, 1, 1, 2, 2, 1, 0, 2, 4, 4, 3, 0, 2, 1, 0, "
            "0, 0, 3, 5, 6, 4, 5, 4, 3, 4, 4, 5, 3, 4, 2, 3, 3, 0, 1 and 2. On the right three sets of six bars: A "
            "with 9, 8, 6, 6, 7 and 4, B with 2, 4, 13, 14, 5 and 2, C with 20, 9, 5, 3, 2 and 1.")
def f(c):
    page(c, FULL, 2.8)
    line = [s[4] for s in play(4, 1000)[201::20]]
    assert line == [1, 0, 1, 1, 0, 0, 1, 1, 2, 2, 1, 0, 2, 4, 4, 3, 0, 2, 1, 0, 0, 0, 3, 5, 6, 4, 5, 4, 3, 4, 4, 5, 3, 4, 2, 3, 3, 0, 1, 2]
    sets = {"A": [line.count(j) for j in range(5)] + [sum(v > 4 for v in line)], "B": [2, 4, 13, 14, 5, 2], "C": [20, 9, 5, 3, 2, 1]}
    assert sets["A"] == [9, 8, 6, 6, 7, 4] and all(sum(v) == 40 for v in sets.values()) and round(sum(line) / 40, 1) == 2.2
    f = pl.Frame(c, (1, 40), (0, 7), box=(0.9, 1.35, 7.6, 5.8))
    f.axes("", "", xticks=(1, 10, 20, 30, 40), yticks=(0, 2, 4, 6), over=0.15)
    c.path([f(i + 1, v) for i, v in enumerate(line)], color=WAY, width=0.9)
    for i, v in enumerate(line):
        c.circle(f(i + 1, v), 0.055, color=WAY, width=0.4, fill=WAY, layer=MARK)
    words(c, 0.4, 6.45, "squares", pos="right")
    words(c, 4.2, 0.4, "moment")
    for (s, v), y in zip(sets.items(), (4.75, 2.95, 1.15)):
        bars(c, 9.3, y, v, 0.062, width=0.42, gap=0.14, names=("0", "1", "2", "3", "4", "5+"))
        words(c, 13.0, y + 0.6, s)
