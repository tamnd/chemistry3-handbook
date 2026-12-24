"""P7, Chapter 6, fig:ent-fuel-cell-heat. What becomes of 1.481 joules for each coulomb."""

from _p7 import STRUT, page
from _p7_06 import CELLS, bar, graph, say

from chb.figlib import FULL, figure, tint

H = CELLS["hydrogen"]
THREE = (0.9, 0.7, 0.5)
assert [round(H.tn - u, 2) for u in THREE] == [0.58, 0.78, 0.98] and [round(H.e - u, 2) for u in THREE] == [0.33, 0.53, 0.73] and round(H.tn - H.e, 2) == 0.25


@figure("p7-06-fuel-cell-heat", size=(FULL, 3.0), kind="graph",
        alt="Three columns of 1.481 joules for each coulomb, for a cell that works at 0.9, 0.7 and 0.5 volts. The work is 0.9, 0.7 and 0.5. The price of haste is 0.33, 0.53 and 0.73. The entropy of the "
            "reaction is 0.25 in all three.")
def columns(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 3), (0, 1.5), (1.5, 0.95, 9.4, 6.6), (), (0, 0.5, 1.0, 1.5), "", "J for one coulomb", yl=["0", "0.5", "1.0", "1.5"])
    for k, u in enumerate(THREE):
        for low, high, ink, t in ((0, u, "ink", 0.6), (u, H.e, "accent", 0.45), (H.e, H.tn, "ink", 0.93)):
            p, q = f(k + 0.2, low), f(k + 0.8, high)
            bar(c, p[0], p[1], q[0], q[1], "ink", tint(ink, t))
            c.text(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), STRUT + f"{high - low:.2f}")
        c.text((f(k + 0.5, 0)[0], 0.5), STRUT + f"at {u} V")
    for y, words in (((H.e + H.tn) / 2, "entropy of the reaction"), (0.87, "price of haste"), (0.25, "work")):
        say(c, (9.7, f(0, y)[1]), words, gap=0)
