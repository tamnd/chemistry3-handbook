"""M1, Chapter 3, fig:avg-cut. The measured curve in equal strips and both averages. The still picture of cut-into-strips, with eight strips."""

from _m1_03 import FULL, GREY, LABEL, MASS, NUM, Graph, below, bold, both, figure, lines, log_axis, mark, page, rect, say, says, soft_hill, strips, tint

N = 8


def equal(n):
    return strips(lines([2.80 + 3.07 * k / n for k in range(n + 1)]))


assert [round(v, -2) for v in both(equal(4))] == [14_800, 56_500] and [round(v, -2) for v in both(equal(8))] == [16_200, 51_600]
assert [round(v, -2) for v in both(equal(20))] == [16_700, 50_200] and below(5.87) == 100


@figure("m1-03-cut-into-strips", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Left: the hill of the mass cut into eight equal strips. Right: two upright scales, one for the number average with 16,200 computed and 18,310 on the certificate, one for the mass average with 51,600 computed and 53,070 on the certificate.")
def cut(c):
    page(c, FULL, 2.95)
    g = Graph(c, (0.45, 1.1, 8.7, 6.4), (2.7, 6.0), (0, 5.4))
    for a, b, w, _ in equal(N):
        rect(c, g.x(a), g.r[1], g.x(b), g.y(5 * w / (b - a)), MASS, tint(MASS, 0.8), 1.0)
    g.line(soft_hill(), GREY, 1.2)
    log_axis(g, grid=False)
    g.names(y=f"{N} equal strips")
    for x, k, ink, kind, words, lo, hi in ((10.2, 0, NUM, "n", "number average", 10_000, 20_000), (12.3, 1, MASS, "w", "mass average", 45_000, 60_000)):
        s = Graph(c, (x, 1.1, x + 0.5, 6.1), (0, 1), (lo, hi))
        s.frame(range(lo, hi + 1, 5000), grid=False)
        v = both(equal(N))[k]
        c.segment((x, s.y(LABEL[k])), (x + 0.9, s.y(LABEL[k])), color=GREY, width=1.3, dash="dashed")
        mark(c, x + 0.45, s.y(v), kind, 0.12)
        say(c, x - 0.1, 6.75, bold(words) if False else words, color=ink)
        assert ink
    c.segment((9.2, 0.6), (9.75, 0.6), color=GREY, width=1.3, dash="dashed")
    say(c, 9.9, 0.6, "value of the certificate", pos="right", color=GREY)
    says(c, 13.35, 0.15, "computed from the measured curve")
