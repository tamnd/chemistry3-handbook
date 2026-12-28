"""M2, Chapter 7, fig:rtb-check-filled. A band with four marks: up to which one is it filled?"""

from _m2_bands import BAND, FULL, band, figure, k_frame, math, np, page, say

MARKS = {"a": 0.25, "b": 0.5, "c": 0.75, "d": 1.0}                 # the share of the waves below the mark


@figure("m2-07-check-half-filled", size=(FULL, 2.6), kind="graph",
        alt="A curve of a band over k from 0 to pi over a, with four level lines. Line a meets the curve at a quarter of the way in k, line b at half, line c at three quarters, and "
            "line d at the end, at the top of the band.")
def check(c):
    page(c, FULL, 2.6)
    f = k_frame(c, (4.0, 1.0, 9.4, 5.9), up=(-2.3, 2.3))
    c.path([f(t, band(t)) for t in np.linspace(0, math.pi, 100)], color=BAND, width=2.2)
    for name, share in MARKS.items():
        t = share * math.pi
        p = f(t, band(t))
        c.segment((4.0, p[1]), (10.2, p[1]), color="ink", width=0.8, dash="dashed")
        if share < 1:
            c.segment(p, (p[0], 1.0), color="muted", width=0.6, dash="dotted")
        say(c, 10.35, p[1], name, pos="right")
    c.label((3.95, 6.1), "E", pos="left", gap=3)
