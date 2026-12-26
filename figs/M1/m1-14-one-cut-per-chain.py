"""M1, Chapter 14: both averages and Đ against the cuts for each chain."""

from _m1_14 import ONE, THREE, TWO, after, graph, page, says, words

from chb.figlib import FULL, figure

H = 2.75


@figure("m1-14-one-cut-per-chain", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two graphs against the cuts for each chain from 0 to 10. Left: the number average falls from 100 to 9 percent, the same for "
             "all samples; the mass averages of the samples with Đ 1, 2 and 3 fall too. Right: Đ starts at 1, 2 and 3 and comes near 2 for "
             "all three.")
def averages(c):
    page(c, FULL, H)
    f = graph(c, (0, 10), (0, 3), (1.0, 1.2, 6.3, 5.8), (0, 5, 10), (0, 1, 2, 3), "cuts for each chain", "average, start of $M_\\mathrm{n}$ = 1")
    g = graph(c, (0, 10), (0, 3), (7.9, 1.2, 13.2, 5.8), (0, 5, 10), (0, 1, 2, 3), "cuts for each chain", "Đ")
    qs = [0.05 * k for k in range(201)]
    c.path([f(q, after(q, 2)[0]) for q in qs], color="ink", width=2.0)
    for d, ink, dash in ((1, ONE, "dashed"), (2, TWO, "solid"), (3, THREE, "dotted")):
        c.path([f(q, after(q, d)[1]) for q in qs], color=ink, width=1.6, dash=dash)
        c.path([g(q, after(q, d)[2]) for q in qs], color=ink, width=1.8, dash=dash)
    c.segment(g(1, 0), g(1, 3), color="muted", width=0.7)
    for x, y, t, ink in ((2.0, 2.6, "began with Đ = 3", THREE), (2.0, 2.2, "began with Đ = 2", TWO), (2.0, 1.8, "began with Đ = 1", ONE)):
        words(c, *f(x + 1.4, y), t, ink, "right")
    words(c, *f(3.4, 1.4), "black: $M_\\mathrm{n}$", "ink", "right")
    words(c, *g(3.2, 2.75), "one cut for each chain", "mutedtext", "right")
    c.segment(g(3.1, 2.75), g(1.1, 2.75), color="muted", width=0.7)
    says(c, 13.2, 6.27, "computed")
