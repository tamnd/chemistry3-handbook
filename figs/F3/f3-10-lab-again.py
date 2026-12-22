"""F3, Chapter 10, fig:odd-lab-again. Four thousand lists drawn from the flour table: how the mean and the limited vote scatter."""

from _f3_10 import FAR, MID, READ
from _f3_10_lab import COPIES, LIMITED, MEANS

from chb.figlib import FULL, figure

BIN = 0.1


def bars(values):
    heights = {}
    for v in values:
        k = int(v // BIN)
        heights[k] = heights.get(k, 0) + 1
    return heights


@figure("f3-10-lab-again", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="Two histograms over one axis from 2 to 9 micrograms per gram. Above, 4000 limited votes make one narrow heap round 3.2. Below, 4000 "
            "means of the same lists make a row of humps: near 3.2 for lists without the 28.95, near 4.3 with one copy of it, near 5.4 "
            "with two and near 6.4 with three.")
def drawn_again(c):
    peaks = [sum(m for m, k in zip(MEANS, COPIES, strict=True) if k == j) / COPIES.count(j) for j in range(4)]
    assert [round(p, 1) for p in peaks] == [3.2, 4.3, 5.4, 6.4]
    for row, (values, colour, scale) in enumerate(((LIMITED, MID, 1.0), (MEANS, READ, 2.6))):
        y = 1500 - 1500 * row
        for k, h in bars(values).items():
            if k * BIN < 9:
                c.polygon([(k * BIN, y), ((k + 1) * BIN, y), ((k + 1) * BIN, y + scale * h), (k * BIN, y + scale * h)], fill=colour, color="#FFFFFF", width=0.3)
        c.segment((2, y), (9, y), width=0.6)
    for t in range(2, 10):
        c.tick((t, 0))
        c.label((t, 0), str(t), pos="below", size="footnotesize", tick=True)
    c.text((4.1, 2150), "limited vote", pos="right", color=MID, gap=0)
    for j, words in enumerate(("28.95 not drawn", "once", "twice", "three times")):
        if j:
            c.text((peaks[j], (0, 1190, 800, 420)[j]), words, pos="center", color=FAR, gap=0)
        else:
            c.text((2.75, 700), words, pos="left", color=FAR, gap=0)
    c.text((6.6, 830), "mean", pos="right", color=READ, gap=0)
    c.text((5.5, -420), "result of one list, in µg/g", pos="center", gap=0)
