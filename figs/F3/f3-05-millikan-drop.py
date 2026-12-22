"""F3, Chapter 5, fig:bud-millikan-drop. A drop of oil between two plates, and the four inputs that all drops share."""

from _f3_05 import LATER, MEAN, READ

from chb.figlib import FULL, figure, tint


@figure("f3-05-millikan-drop", size=(FULL * 0.9, 2.2), kind="apparatus",
        alt="Two flat plates, one above the other, with a drop of oil between them. A voltmeter is joined to both plates. Two dashed hairlines cross "
            "the space. Four words mark the shared inputs: the voltmeter, the gap of 16 millimetres, the hairlines, and the air that holds the "
            "drop back.")
def millikan_drop(c):
    for y in (0, 6.4):
        c.polygon([(0, y), (13, y), (13, y + 0.5), (0, y + 0.5)], width=0.9, fill=tint("muted", 0.6))
    for y in (2.2, 4.7):
        c.segment((2.5, y), (11.6, y), color=READ, width=0.9, dash="dashed")
    c.circle((6.4, 3.5), 0.32, color=LATER, width=0.9, fill=tint(LATER, 0.5))
    c.arrow((6.4, 3.1), (6.4, 1.2), color="ink", width=1.0)
    c.text((6.8, 1.25), "weight", pos="right", gap=0)
    c.arrow((6.4, 3.9), (6.4, 5.6), color=MEAN, width=1.0)
    c.text((6.8, 5.55), "the air holds back", pos="right", gap=0, color=MEAN)
    c.path([(0, 6.65), (-3.0, 6.65), (-3.0, 4.3)], width=0.9)
    c.path([(0, 0.25), (-3.0, 0.25), (-3.0, 2.5)], width=0.9)
    c.circle((-3.0, 3.4), 0.9, width=1.0, fill="white")
    c.text((-3.0, 3.4), "V")
    c.text((-4.2, 3.4), "voltmeter", pos="left", gap=0, color=MEAN)
    c.arrow((13.9, 3.45), (13.9, 6.4), width=0.8)
    c.arrow((13.9, 3.45), (13.9, 0.5), width=0.8)
    c.text((14.3, 3.9), "plates,", pos="right", gap=0, color=MEAN)
    c.text((14.3, 3.0), "16.00 mm", pos="right", gap=0, color=MEAN)
    c.text((2.6, 3.45), "hairlines", pos="right", gap=0, color=MEAN)
