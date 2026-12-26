"""M1, Chapter 14: the cuts for each chain of the peg after one summer and after two."""

from _m1_14 import ONE, SUMMERS, TWO, dot, graph, lines, page, peg, says, words

from chb.figlib import FULL, figure

H = 2.2


@figure("m1-14-answer-peg", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three points of the cuts for each chain: 0 for the new peg, 0.13 after one summer and 2.10 after two. An arrow shows that the "
             "second summer brought 1.97.")
def peg_cuts(c):
    page(c, FULL, H)
    f = graph(c, (-0.2, 2.2), (0, 2.4), (1.3, 1.25, 10.6, 4.45), (0, 1, 2), (0, 1, 2), "summers on the line", "cuts for each chain, $q$")
    first = round(peg(0)[0], -2)
    pts = [(k, first / round(peg(q)[0], -2) - 1) for k, (q, _) in enumerate(SUMMERS)]
    c.path([f(*p) for p in pts], color=ONE, width=1.0, dash="dashed")
    for k, p in enumerate(pts):
        dot(c, f(*p))
        words(c, f(*p)[0] - 0.2 if k == 2 else f(*p)[0], f(*p)[1] + (0.05 if k == 2 else 0.35), "0" if k == 0 else f"{p[1]:.2f}", ONE, "left" if k == 2 else "center")
    a, b = f(2, pts[1][1]), f(2, pts[2][1])
    c.segment(f(1.1, pts[1][1]), (a[0] + 0.5, a[1]), color="muted", width=0.7, dash="dotted")
    c.path([(a[0] + 0.35, a[1]), (b[0] + 0.35, b[1])], color=TWO, width=1.2, arrow="->")
    lines(c, 11.0, (a[1] + b[1]) / 2, ("1.97 in", "one summer"), TWO, "right")
    says(c, 13.2, 0.3, "simulated")
