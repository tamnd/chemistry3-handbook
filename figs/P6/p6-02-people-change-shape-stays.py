"""P6, Chapter 2, fig:bol-shape-stays. One player in one long game, and the bars of this player."""

from _p6_02 import FACTOR, FULL, MARK, WAY, bars, holding, page, pl, play, rect, words

from chb.figlib import figure

PLAYER = 0


@figure("p6-02-people-change-shape-stays", size=(FULL, 2.7), kind="graph",
        alt="On the left a jagged line for one player during 2000 draws, between 0 and 13 squares. On the right "
            "falling bars for 0 to 10 squares from 200 000 draws of the same player, and points of the full count "
            "that lie on the bars.")
def f(c):
    page(c, FULL, 2.7)
    game = [s[PLAYER] for s in play(7, 200000)]
    short, long = game[:2001], game[200:]
    count = [v / 10 for v in holding(10, 30)]
    f = pl.Frame(c, (0, 2000), (0, 15), box=(0.95, 1.3, 7.5, 5.7))
    f.axes("", "", xticks=(0, 500, 1000, 1500, 2000), yticks=(0, 5, 10, 15), over=0.15)
    pts = [(0, short[0])]
    for t in range(1, 2001):
        if short[t] != short[t - 1]:
            pts += [(t, short[t - 1]), (t, short[t])]
    pts.append((2000, short[-1]))
    c.path([f(*p) for p in pts], color=WAY, width=0.9)
    words(c, 0.6, 6.25, "squares", pos="right")
    words(c, 4.2, 0.4, "draws")
    share = [long.count(j) / len(long) for j in range(11)]
    assert max(abs(a - b) for a, b in zip(share, count)) < 0.012, [round(a - b, 3) for a, b in zip(share, count)]
    bars(c, 8.75, 1.3, share, 17.5, width=0.3, gap=0.1, names=[str(j) if j % 2 == 0 else "" for j in range(11)])
    for j in range(11):
        c.circle((8.75 + 0.4 * j + 0.15, 1.3 + 17.5 * count[j]), 0.07, color=FACTOR, width=0.5, fill=FACTOR, layer=MARK)
    words(c, 8.6, 6.25, "share of the time", pos="right")
    words(c, 10.9, 0.4, "squares in hand")
    c.circle((10.6, 4.9), 0.07, color=FACTOR, width=0.5, fill=FACTOR, layer=MARK)
    words(c, 10.8, 4.9, "all ways", pos="right", color=FACTOR)
    rect(c, 10.45, 4.15, 10.75, 4.45, color=WAY, fill=WAY, k=0.6, width=0.7)
    words(c, 10.8, 4.3, "this player", pos="right", color=WAY)
