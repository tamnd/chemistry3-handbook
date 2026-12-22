"""F3, Chapter 9, fig:fit-problem-hidden-order. Eight residuals against x, each with the number of its run."""

from _f3_09 import REST, dots, fit, frame, near

from chb.figlib import WIDE, figure

X, Y = [5, 2, 3, 8, 4, 7, 6, 1], [12.7, 6.9, 9.4, 19.9, 12.1, 18.6, 17.1, 7.3]
F = fit(X, Y)
assert near(F.b, 2.029, 3) and near(F.a, 3.87, 2) and near(F.u, 1.04, 2) and sum((k - 3.5) * (x - 4.5) for k, x in enumerate(X)) == 0
assert near(fit(list(range(1, 9)), [round(d, 12) for d in F.d]).b, 0.39, 2)
FLAT = [round(y - 0.4 * (k - 3.5), 9) for k, y in enumerate(Y)]
assert near(fit(X, FLAT).b, 2.029, 3) and near(fit(X, FLAT).u, 0.065, 3)
UP = sorted(zip(X, FLAT, strict=True))
assert near(fit([x for x, _ in UP], [round(y + 0.4 * (k - 3.5), 9) for k, (_, y) in enumerate(UP)]).b, 2.43, 2)


@figure("f3-09-problem-hidden-order", size=(WIDE, 2.4), kind="graph",
        alt="Eight residuals between -1.3 and 1.4 against x from 1 to 8, in no visible order. The numbers of the runs at x = 1 to 8 are "
            "8, 2, 3, 5, 1, 7, 6 and 4.")
def hidden_order(c):
    f = frame(c, (0, 9), (-2, 2), (0, 0, 9.0, 4.4), x="x", y="d", xticks=(1, 2, 3, 4, 5, 6, 7, 8), yticks=(-2, -1, 0, 1, 2), xat=-2, grid=False)
    c.segment(f(0, 0), f(9, 0), width=0.8)
    dots(f, X, F.d, color=REST, r=2.6)
    for k, (x, d) in enumerate(zip(X, F.d, strict=True)):
        c.label(f(x, d), str(k + 1), pos="right", gap=5, color=REST)
