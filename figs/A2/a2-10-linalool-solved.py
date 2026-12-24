"""A2, Chapter 10, fig:crs-solved. Linalool with the threads of COSY and HMBC that hold its three joints."""

from _a2_10 import COSY, FULL, HMBC, PLACE, STRUT, drawn, figure, jump, page, tag


@figure("a2-10-linalool-solved", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="The skeleton of linalool with the letters A to J at its carbon atoms. Blue threads run between A and D, between I and C and between I and F. "
            "Dashed orange arrows run from D to E, from G to A, from G to F, from F to G and from I to B.")
def solved(c):
    page(c, FULL, 3.2)
    d = drawn(c, "linalool", 6.75, 4.55, 2.0)
    for n, angle in (("G", 0), ("E", 90), ("A", 180), ("F", 100), ("D", 0), ("I", 270), ("C", 90), ("B", 200), ("H", 180), ("J", 180)):
        tag(c, d, PLACE[n], n, angle, 0.38)
    for a, b, up in ((10, 11, -0.32), (4, 5, 0.32), (5, 6, 0.32)):
        jump(c, d, a, b, "COSY", up, (0.15, 0.15), both=True)
    for a, b, up in ((11, 7, -0.6), (8, 10, 0.45), (8, 6, -0.62), (6, 8, -0.5), (5, 2, 0.75)):
        jump(c, d, a, b, "HMBC", up, (0.17, 0.2))
    c.segment((0.6, 1.0), (1.6, 1.0), color=COSY, width=1.8)
    c.text((1.75, 1.0), STRUT + "COSY: both protons are partners", pos="right", gap=0, color="mutedtext")
    c.arrow((0.6, 0.45), (1.6, 0.45), color=HMBC, width=1.6, dash="dashed")
    c.text((1.75, 0.45), STRUT + "HMBC: two or three bonds", pos="right", gap=0, color="mutedtext")
