"""F3, Chapter 4, fig:tru-one-pipette-all-week. One pipette for five days, and a new one on each day."""

from _f3_04 import MEAN, READ, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WORK = [0.03, -0.04, 0.02, 0.04, -0.03]       # the small error of the day, in percent
SAME = [0.4] * 5                              # the error of the pipette
OTHER = [0.4, -0.2, 0.1, -0.35, 0.2]
A = [p + w for p, w in zip(SAME, WORK, strict=True)]
B = [p + w for p, w in zip(OTHER, WORK, strict=True)]
assert abs(mean(A) - 0.40) < 0.006 and abs(mean(B) - 0.03) < 0.006


@figure("f3-04-one-pipette-all-week", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two panels with the error of five days in percent. With one pipette all five dots lie close to plus 0.4, far above the "
            "dashed line at zero. With another pipette each day the dots jump from minus 0.4 to plus 0.4, and their mean is near zero.")
def one_pipette(c):
    f = ph.Frame(c, (-0.9, 13.6), (-0.62, 0.62))
    for x0, v, title in ((0, A, "the same pipette each day"), (7.4, B, "another pipette each day")):
        c.segment(f(x0, -0.52), f(x0, 0.55), width=0.6)
        for k in (-0.4, -0.2, 0, 0.2, 0.4):
            c.segment(f(x0, k), f(x0 - 0.08, k), width=0.6)
            c.text(f(x0 - 0.18, k), f"{k:+.1f}".replace("-", "\u2212") if k else "0", size="footnotesize", pos="left", gap=0)
        c.segment(f(x0, 0), f(x0 + 5.7, 0), width=0.8, dash="dashed")
        c.segment(f(x0 + 0.4, mean(v)), f(x0 + 5.6, mean(v)), color=MEAN, width=1.4)
        for i, y in enumerate(v):
            c.point(f(x0 + 1 + i, y), color=READ, r=3.0)
            c.text(f(x0 + 1 + i, -0.6), ("Mon", "Tue", "Wed", "Thu", "Fri")[i], size="footnotesize", pos="center")
        c.text(f(x0 + 2.9, 0.66), title, pos="center")
    c.text(f(-0.9, 0.79), "error, in percent", pos="right", gap=0)
