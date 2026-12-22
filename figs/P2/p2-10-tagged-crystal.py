"""P2, Chapter 10, fig:sto-tagged-crystal. Marked ions go from the full solution into the layer of the crystal."""

from _p2_10 import MARK, box, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

WATER, LAYER, SWAP = 100, 300, 10
MARKS = [100.0]
for _ in range(40):
    m = MARKS[-1]
    MARKS.append(m - SWAP * m / WATER + SWAP * (100 - m) / LAYER)
END = 100 * WATER / (WATER + LAYER)
assert END == 25 and abs(MARKS[40] - END) < 0.3
assert abs(MARKS[10] - (25 + 75 * (1 - 0.1 - 1 / 30) ** 10)) < 1e-9
PLAIN = tint("#6F7A86", 0.6)


@figure("p2-10-tagged-crystal", size=(FULL, 2.6), kind="graph",
        alt="Left: two drawings with 5 ions in the water over a layer of 15 ions. At the start all 5 in the water are "
            "marked and none in the layer. At the end 1 in the water and 4 in the layer are marked. Right: the marked ions "
            "against the time. Those in the water fall from 100 to 25, those in the layer rise from 0 to 75.")
def tagged(c):
    for y, wet, dry, words in ((3.4, {0, 1, 2, 3, 4}, set(), "start"), (0, {2}, {1, 5, 9, 13}, "end")):
        box(c, 0, y, 9.4, y + 2.7)
        for k in range(15):
            c.circle((0.65 + 0.58 * k, y + 0.42), 0.26, color="ink", width=0.5, fill=MARK if k in dry else PLAIN)
        for k in range(5):
            c.circle((1.2 + 1.7 * k, y + 1.45 + 0.55 * (k % 2)), 0.26, color="ink", width=0.5, fill=MARK if k in wet else PLAIN)
        c.text((9.7, y + 1.3), words, pos="right", gap=0)
    f = pl.Frame(c, (0, 40), (0, 110), box=(14.8, 0.4, 25.2, 6.0))
    f.axes("\\text{time}", "\\text{marked ions}", xunit="\\text{min}", xticks=[0, 10, 20, 30, 40], yticks=[0, 25, 50, 75, 100])
    for k, m in enumerate(MARKS):
        c.circle(f(k, m), 0.1, color=None, fill=MARK)
        c.circle(f(k, 100 - m), 0.1, color=MARK, width=0.7, fill="white")
    c.text(f(16, 85), "in the layer", pos="right", gap=0)
    c.text(f(16, 14), "in the water", pos="right", gap=0, color=MARK)
