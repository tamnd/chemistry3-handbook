"""A3, Chapter 5, fig:glw-clock. The glow after a flash, computed from the lifetime of 19 ns."""

from _a3_05 import GLOW, GREY, LIFE, NARROW, ball, exp, graph, page, words

from chb.figlib import figure


@figure("a3-05-glow-and-its-clock", size=(NARROW, 2.8), kind="graph",
        alt="A falling curve from 100 percent at zero to 2 percent at 80 nanoseconds. Steps are marked at 19, 38 and 57 "
            "nanoseconds, with 37, 14 and 5 percent.")
def fig(c):
    page(c, NARROW, 2.8)
    f = graph(c, (1.5, 1.35, 11.7, 6.2), (0, 80), (0, 100), (0, 20, 40, 60, 80), (0, 50, 100), "time after the flash / ns", "glow / \\%")
    f.curve(lambda t: 100 * exp(-t / LIFE), color=GLOW, width=2.0)
    for i, s in enumerate(("37 \\%", "14 \\%", "5 \\%"), 1):
        v = 100 * exp(-i)
        assert s == f"{v:.0f} \\%"
        p = f(LIFE * i, v)
        ball(c, *p, 0.1)
        c.segment((p[0], 1.35), p, color=GREY, width=0.7, dash="dashed")
        words(c, p[0] + 0.2, p[1] + 0.3, s, pos="right", color=GLOW)
    p, q = f(0, 0), f(LIFE, 0)
    c.arrow((p[0] + 0.05, p[1] + 0.3), (q[0] - 0.05, p[1] + 0.3), color="ink", width=0.8, both=True)
    words(c, (p[0] + q[0]) / 2, p[1] + 0.62, "19 ns")
