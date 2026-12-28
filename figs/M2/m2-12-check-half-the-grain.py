"""One known point and three marks: which time belongs to half the grain?"""

from _m2_making import *


@figure("m2-12-check-half-the-grain", size=(3.96, 2.9), aspect="auto", kind="graph",
        alt="A graph of the time in hours against the grain in micrometres. A known point stands at 10 micrometres and 14 hours. At 5 micrometres there are three marks: a at 7 hours, b at 3.5 hours and c at 1.75 hours.")
def half(c):
    page(c, 3.96, 2.9)
    at = plot(c, 1.1, 1.25, 8.4, 5.2, (0, 12), (0, 16), [0, 5, 10], [0, 4, 8, 12, 16], "grain in µm", "time in h")
    c.segment(at(5, 0), at(5, 16), color=tint(GREY, 0.4), width=0.9, dash="dashed")
    p = at(10, 14)
    c.circle(p, 0.13, fill=TEAL, color=TEAL)
    words(c, p[0] - 0.25, p[1] + 0.05, "known: 10 µm, 14 h", "left", TEAL)
    for t, h in (("a", 7), ("b", 3.5), ("c", 1.75)):
        q = at(5, h)
        c.circle(q, 0.12, fill="white", color=ROSE, width=1.8)
        words(c, q[0] + 0.25, q[1], t, "right", ROSE)
