"""O3, Chapter 9, fig:cuh-common-one-is-a-trap. The common complex in a deep valley with a high pass, the rare one with a lower pass."""

from _o3_09 import A_INK, B_INK, R, hills, level, model, page, ratio, say

from chb.figlib import FULL, figure

VY, TX, TY = 5.7, 70.0, 64.3
assert round(ratio(VY)) == 10 and round(ratio(TX - TY)) == 10


@figure("o3-09-common-one-is-a-trap", size=(FULL, 2.95), kind="energy-profile",
        alt="An energy curve. Complex X lies in the deeper valley at 0 and has the higher pass at 70 kilojoules per mole, which leads to "
            "the product S. Complex Y lies at 5.7 and has the lower pass at 64.3, which leads to the product R. The complexes stand 10 to "
            "1, and the products S to R 1 to 10.")
def views(c):
    page(c, FULL, 2.95)
    f = hills(c, (1.0, 1.35, 12.6, 6.1), 0, VY, 34, TX, TY, -30, 74, names=("X", "Y", "S", "R"), width=1.9)
    ta, tb, va, vb = f(2, TX), f(8.4, TY), f(4, 0), f(6.4, VY)
    m = f(5.2, 0)[0]
    level(c, tuple(ta), (f(5.9, 0)[0], ta[1]))
    level(c, tuple(tb), (f(4.5, 0)[0], tb[1]))
    c.arrow((m, ta[1] + 0.65), (m, ta[1] + 0.02), color="accent", width=1.5)
    c.arrow((m, tb[1] - 0.65), (m, tb[1] - 0.02), color="accent", width=1.5)
    say(c, m, ta[1] + 0.95, "5.7 kJ/mol: S : R = 1 : 10", color="accent")
    level(c, (f(4, 0)[0], va[1]), (f(5.8, 0)[0], va[1]))
    level(c, (f(4.9, 0)[0], vb[1]), (f(6.4, 0)[0], vb[1]))
    say(c, f(5.35, 0)[0], va[1] - 0.8, "5.7 kJ/mol: X : Y = 10 : 1", color="mutedtext")
    say(c, f(2, 0)[0], ta[1] + 0.35, "high pass", color=A_INK)
    say(c, f(8.4, 0)[0], tb[1] + 0.35, "lower pass", color=B_INK)
    say(c, f(5.2, 0)[0], f(0, 34)[1] + 0.3, "let go and turn", color="mutedtext")
    model(c, 13.3, 0.25)
