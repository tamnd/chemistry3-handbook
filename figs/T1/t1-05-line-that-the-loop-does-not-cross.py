"""T1, Chapter 5, Section 3. The line round the whole plant and the streams that cross it."""

from _t1 import LINE, dotted_box, page, words
from _t1_05 import MARK, S, loop

from chb.figlib import FULL, figure

H = 2.9


@figure("t1-05-line-that-the-loop-does-not-cross", size=(FULL, H), kind="drawing",
        alt="The loop with a dotted line round the whole of it. Three streams cross the line, and a ring marks each crossing: stream 1, the fresh gas, with 100 mol, stream 4, the ammonia, with 45 mol, and stream 6, which leaves the plant, with 10 mol. The recycle, stream 7, with 390 mol, runs inside the line and does not touch it.")
def way(c):
    page(c, FULL, H)
    y = 3.3
    ways = loop(c, y, up=2.3, down=1.75, x={"in": 0.2, "out": 13.25}, numbers=(2, 3, 5, 7), text={7: f"recycle, {S.total(7):.0f} mol"})
    box = (1.75, 1.75, 12.0, 6.7)
    dotted_box(c, *box)
    inside = lambda p: box[0] < p[0] < box[2] and box[1] < p[1] < box[3]
    assert [n for n, p in ways.items() if inside(p[0]) != inside(p[-1])] == [1, 4, 6]
    for q in ((box[0], y), (8.4, box[1]), (box[2], y)):
        c.circle(q, 0.2, color=LINE, width=2.0, layer=MARK)
    words(c, 0.9, y + 0.62, ["fresh gas", "100 mol"], line=0.36)
    words(c, 8.75, 1.3, "ammonia, 45 mol", pos="right")
    words(c, 12.7, y + 0.9, ["purge", "10 mol"], line=0.36)
    words(c, 3.75, 2.1, "never crosses it: 7", colour=LINE)
