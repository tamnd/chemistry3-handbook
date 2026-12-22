"""P2, Chapter 2, fig:sol-dilution-boxes. The box grows and the count stays."""

from _p2_02 import MARK, places, tint, view_box

from chb.figlib import FULL, figure

N, R = 8, 0.27
VIT = "#D9730D"         # vitamin C, the same orange as in Chapter 6


@figure("p2-02-dilution-boxes", size=(FULL, 2.05), kind="particles",
        alt="Two boxes with an arrow between them, marked water. The left box holds eight molecules close together. "
            "The right box is three times as large and holds the same eight, far apart.")
def dilution_boxes(c):
    small, large = 3.0, 9.0
    y = 3.4
    view_box(c, 0, 0, small, y)
    view_box(c, small + 4.0, 0, small + 4.0 + large, y)
    for x0, wide, seed in ((0, small, 3), (small + 4.0, large, 11)):
        for p in places(0.1, 0.1, wide - 0.1, y - 0.1, [R] * N, seed=seed, gap=0.14):
            c.circle((x0 + p[0], p[1]), R, color="ink", width=0.5, fill=VIT)
    c.arrow((small + 0.6, y / 2), (small + 3.4, y / 2), color=MARK, width=1.2)
    c.text((small + 2.0, y / 2 + 0.4), "add water")
    c.label((small / 2, 0), "V_1,\\ c_1", pos="below")
    c.label((small + 4.0 + large / 2, 0), "V_2 = 3V_1,\\ c_2 = c_1/3", pos="below")
