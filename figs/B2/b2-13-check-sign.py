"""B2, Chapter 13, check sign."""

from _b2_13 import DOWN, GREY, graph, page, tint, words

from chb.figlib import FULL, figure

H = 2.3


@figure("b2-13-check-sign", size=(FULL, H), kind="graph",
        alt="Two pairs of bars. Substance X has 5.0 before and 4.6 after. Substance Y has 0.10 before and 0.50 after.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 8), (0, 6), (1.4, 0.9, 12.6, 4.9), (), range(0, 7), "", "amount, mmol/L")
    for x, (name, a, b) in ((2, ("X", 5.0, 4.6)), (6, ("Y", 0.10, 0.50))):
        for s, v, ink, when in ((-0.65, a, GREY, "before"), (0.65, b, DOWN, "after")):
            p, q = f(x + s - 0.5, 0), f(x + s + 0.5, v)
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(ink, 0.35), color=ink, width=1.0)
            words(c, (p[0] + q[0]) / 2, q[1] + 0.28, f"{v:.2f}")
            words(c, (p[0] + q[0]) / 2, 0.55, f"{name}, {when}")
