"""F2, Chapter 5, fig:mak-pipette-to-flask. A dilution in four steps: 10.00 mL of the stock into a flask of 100 mL."""

from _f2_04_pipette import outline, pipette
from _f2_05 import DEEP, PALE, PUSH, WATER, dropper, flask, on_its_head, ring, tint

from chb.figlib import FULL, figure

SHAPE = outline(r=0.28, bulb=0.75, low=5.0, body=5.0, high=5.0)
MARK, TOP = 12.0, 15.0
THIN = tint(WATER, 0.76)


@figure("f2-05-pipette-to-flask", size=(FULL, 3.1), panels=4, cols=4, kind="apparatus",
        alt="Four steps. A pipette with one mark takes 10 millilitres of the dark stock from a small beaker. It lets them run out into an empty flask of 100 millilitres. Water comes in from "
            "a dropper up to the ring. The closed flask is turned over, and the solution is pale and the same all over.")
def dilute(a, b, d, e):
    for c, cap in ((a, "take 10.00 mL"), (b, "let it run out"), (d, "fill to the ring"), (e, "turn it ten times")):
        c.view(-4.9, 4.9, -1.0, 24.5)
        c.caption = cap
    a.path([(-2.4, 0), (2.4, 0), (2.4, 3.4), (-2.4, 3.4)], closed=True, color=None, fill=DEEP)
    a.segment((-2.4, 3.4), (2.4, 3.4), color=WATER, width=0.8)
    a.path([(-2.65, 5.4), (-2.4, 5.1), (-2.4, 0), (2.4, 0), (2.4, 5.4)], width=1.0)
    pipette(a, (0, 1.0), level=MARK, mark=MARK, shape=SHAPE)
    a.text((2.6, 2.0), "stock", pos="right", gap=1, size="footnotesize")
    a.text((0.8, 1.0 + MARK), "ring", pos="right", gap=1, size="footnotesize")
    p = flask(b, (0, 0), 100, volume=5.0, fill=DEEP)
    pipette(b, (0.2, p.outline[-1][1] - 3.4), level=5.4, low=0.0, mark=MARK, shape=SHAPE)
    b.segment((0.22, p.outline[-1][1] - 3.4), (0.42, 1.2), color=tint(WATER, 0.3), width=1.2)
    b.path([(2.0, 21.5), (2.0, 18.5)], color=WATER, width=1.2, arrow="->")
    q = flask(d, (0, 0), 100, fill=PALE)
    for i, z in enumerate((3.4, 2.7, 2.0, 1.3)):
        d.path(ring(q.outline, q.at, None, z), closed=True, color=None, fill=tint(WATER, 0.80 - 0.08 * i))
    d.path([(r, z) for r, z in q.outline], width=0.9)
    d.path([(-r, z) for r, z in q.outline], width=0.9)
    dropper(d, (0, q.outline[-1][1] + 0.9), length=7.0)
    on_its_head(e, (0, 2.2), 100, fill=THIN)
    e.path([(4.2, 18.0), (4.2, 7.0)], color=PUSH, width=1.2, arrow="<->")
