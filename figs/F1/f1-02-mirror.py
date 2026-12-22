"""F1, Chapter 2, fig:lgs-mirror. Ten to the power x and the logarithm of x are mirror images."""

from _f1_02 import BLUE, GREEN, RED, lg

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LOW, HIGH = -1.2, 4.0


@figure("f1-02-mirror", size=(WIDE, 3.0), kind="graph",
        alt="The curve of ten to the power x rises steeply through (0, 1) and (0.30, 2). The curve of the logarithm of x is its mirror image "
            "in the diagonal and goes through (1, 0) and (2, 0.30). A dashed line joins each pair of points across the diagonal.")
def mirror(c):
    f = ph.Frame(c, (LOW, HIGH), (LOW, HIGH), box=(0, 0, 11.4, 11.4))
    c.segment(f(LOW, 0), f(HIGH, 0), color="muted", width=0.7, arrow="->")
    c.segment(f(0, LOW), f(0, HIGH), color="muted", width=0.7, arrow="->")
    for k in (-1, 1, 2, 3):
        c.tick(f(k, 0), (0, 1), length=4)
        c.tick(f(0, k), (1, 0), length=4)
        c.label(f(k, 0), str(k), pos="below", size="footnotesize", gap=4, tick=True)
        c.label(f(0, k), str(k), pos="left", size="footnotesize", gap=4, tick=True)
    c.segment(f(LOW, LOW), f(HIGH - 0.1, HIGH - 0.1), color="muted", width=0.9, dash="dashed")
    c.curve(f.fn(lambda x: 10 ** x, LOW, lg(HIGH), n=300), color=BLUE, width=1.7)
    c.curve(f.fn(lg, 10 ** LOW, HIGH, n=900), color=GREEN, width=1.7)
    for p in ((0, 1), (lg(2), 2)):
        q = p[::-1]
        c.segment(f(*p), f(*q), color=RED, width=0.8, dash="dotted")
        c.points([f(*p), f(*q)], color=RED, r=2.6)
    c.label(f(lg(2), 2), "(0.30, 2)", pos="right", gap=6)
    c.label(f(2.0, 0.66), "(2, 0.30)", pos="right", gap=2)
    c.label(f(0.72, 3.6), "10^{x}", pos="right", color=BLUE, gap=0)
    c.label(f(3.4, 0.22), r"\log_{10} x", pos="center", color=GREEN, gap=0)
