"""P6, Chapter 2, fig:bol-lab-means. The mean of ten notes against the count, with its stray."""

from _p6_02 import ENERGY, FULL, GREY, bars, five_and_more, holding, page, play, words

from chb.figlib import figure


@figure("p6-02-lab-means", size=(FULL, 2.5), kind="graph",
        alt="Six bars for the expected numbers of players: 2.31, 1.82, 1.43, 1.11, 0.86 and 2.48, each with a thin "
            "line for the stray. Crosses mark the means of the ten notes: 2.4, 1.9, 1.5, 1.0, 0.6 and 2.6.")
def f(c):
    page(c, FULL, 2.5)
    want = five_and_more(holding(10, 30))
    notes = play(7, 380)[200::20]
    assert len(notes) == 10
    got = [sum(s.count(j) for s in notes) / 10 for j in range(5)] + [sum(v > 4 for s in notes for v in s) / 10]
    assert got == [2.4, 1.9, 1.5, 1.0, 0.6, 2.6]
    tops = bars(c, 2.6, 1.3, want, 1.35, width=0.9, gap=0.5, names=("0", "1", "2", "3", "4", "5+"), k=0.75)
    for (x, y), s, g in zip(tops, (0.55, 0.40, 0.38, 0.39, 0.36, 0.38), got):
        c.segment((x + 0.25, y - 1.35 * s), (x + 0.25, y + 1.35 * s), width=0.9, color=GREY)
        for d in (-1, 1):
            c.segment((x + 0.15, y + 1.35 * d * s), (x + 0.35, y + 1.35 * d * s), width=0.9, color=GREY)
        q = 1.3 + 1.35 * g
        c.segment((x - 0.3, q - 0.12), (x - 0.06, q + 0.12), width=1.5, color=ENERGY)
        c.segment((x - 0.3, q + 0.12), (x - 0.06, q - 0.12), width=1.5, color=ENERGY)
    words(c, 6.7, 0.4, "squares in hand")
    words(c, 0.4, 5.9, "players", pos="right")
