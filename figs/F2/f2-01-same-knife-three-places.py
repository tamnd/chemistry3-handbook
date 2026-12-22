"""F2, Chapter 1, fig:rsk-same-knife. One knife in three places."""

from _f2_01 import CLOTH, HOT, WATER, WOOD, hand, knife, table, tint

from chb.figlib import FULL, figure


@figure("f2-01-same-knife-three-places", size=(FULL, 1.75), panels=3, kind="drawing",
        alt="One knife three times. A: it stands in a wooden block, only the handle is out. B: a hand holds it and cuts a carrot on a board, "
            "and the other hand is near the blade. C: it lies in a bowl with foam on the water, and a hand reaches into the foam.")
def same_knife(a, b, d):
    for c, cap in ((a, "in the block"), (b, "in the hand"), (d, "in the washing water")):
        c.view(-2.65, 2.85, -0.2, 3.5)
        c.caption = cap
        table(c, -2.5, 2.5, 0, legs=False)
    knife(a, (0.5, 0.35), 118, 1.0)
    a.polygon([(0.75, 0.02), (1.2, 0.35), (0.35, 2.0), (-0.75, 1.45), (0.0, 0.02)], fill=tint(WOOD, 0.35), color=WOOD, width=1.0)
    b.rounded_rect(-2.2, 0.02, 1.7, 0.22, 0.05, fill=tint(WOOD, 0.65), color=WOOD, width=0.8)
    b.path([(-2.0, 0.42), (-1.7, 0.26), (0.1, 0.24), (0.25, 0.45), (0.1, 0.72), (-1.7, 0.6)], closed=True, fill=tint("#E07A1F", 0.3), color="#E07A1F", width=0.8)
    for k in range(3):
        b.circle((0.75 + 0.3 * k, 0.4), 0.19, fill=tint("#E07A1F", 0.3), color="#E07A1F", width=0.8)
    knife(b, (0.05, 0.62), 30, 0.95)
    hand(b, (1.5, 1.42), 38, 0.62, CLOTH[0])
    hand(b, (-0.3, 0.75), 155, 0.72, CLOTH[0])
    d.path([(-2.0, 1.7), (-1.6, 0.05), (1.6, 0.05), (2.0, 1.7)], closed=True, fill=tint(WATER, 0.62), color=None)
    knife(d, (-0.95, 0.45), 8, 0.85)
    d.path([(-2.1, 1.9), (-1.65, 0.05), (1.65, 0.05), (2.1, 1.9)], width=1.6)
    for i in range(12):
        d.circle((-1.75 + 0.32 * i, 1.72 + 0.1 * (i % 3)), 0.24, fill="white", color=tint(WATER, 0.3), width=0.6)
    hand(d, (-0.35, 1.2), 62, 0.82, CLOTH[0])
    for i in (2, 3, 6, 7):
        d.circle((-1.75 + 0.32 * i, 1.62), 0.2, fill="white", color=tint(WATER, 0.3), width=0.6)
    d.text((-1.35, 2.75), "?", size="Large", color=HOT, gap=0)
