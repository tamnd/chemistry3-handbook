"""P8, Chapter 10, fig:stl-problem-delta. Three grains, three paths."""

from _p8_10 import BACK, RED, STRUT, TEAL, VIOLET, WATER, arrow, dot, grain, page, tint, words

from chb.figlib import figure


@figure("p8-10-problem-delta", size=(5.3, 2.7), kind="drawing",
     alt="A river enters from the left at the surface of a deep lake. Three paths begin there. Path A comes to the floor close to the river. Path B comes to the floor before the middle of the lake. Path C sinks only a little and leaves the lake at the right end. Above the lake three grains are drawn: 50 µm, 5 µm and 0.5 µm.")
def problem_delta(c):
    page(c, 5.3, 2.7)
    c.polygon([(1.6, 4.3), (12.9, 4.3), (12.9, 1.0), (2.2, 1.0), (1.6, 3.7)], fill=tint(WATER, 0.84), color=None, width=0, layer=BACK)
    c.polygon([(0.3, 4.3), (1.6, 4.3), (1.6, 3.7), (0.3, 3.7)], fill=tint(WATER, 0.84), color=None, width=0, layer=BACK)
    c.segment((0.3, 4.3), (12.9, 4.3), color=WATER, width=1.4)
    c.path([(0.3, 3.7), (1.6, 3.7), (2.2, 1.0), (12.9, 1.0)], color="#8B5E34", width=2.0)
    c.path([(0.4, 4.02), (1.4, 4.02)], color=WATER, width=1.5, arrow="->")
    for q, n, col, dash in (((3.3, 1.05), "A", RED, "solid"), ((6.6, 1.05), "B", TEAL, "dashed"), ((12.8, 4.0), "C", VIOLET, "dash dot")):
        c.path([(1.7, 4.22), q], color=col, width=1.8, dash=dash, arrow="->")
        t = 0.72
        c.text((1.7 + (q[0] - 1.7) * t + 0.2, 4.22 + (q[1] - 4.22) * t + (0.25 if n != "C" else -0.35)), STRUT + n, pos="right", color=col, gap=0)
    for x, r, n in ((3.2, 0.42, "50 µm"), (6.6, 0.2, "5 µm"), (9.8, 0.07, "0.5 µm")):
        grain(c, x, 5.55, r)
        c.text((x + r + 0.2, 5.55), STRUT + n, pos="right", gap=0)
    c.text((0.75, 4.75), STRUT + "river", pos="center", color=WATER, gap=0)
    words(c, 9.5, 0.5, "floor of the lake")
