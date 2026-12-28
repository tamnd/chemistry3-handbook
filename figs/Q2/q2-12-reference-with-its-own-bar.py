"""Q2, Chapter 12, fig:err-reference-bar. Four molecules with the measured value, its bar and the computed value."""
from _q2_12 import FORCE, FULL, KCAL, MEASURED, STRUT, computed, figure, frame, lines, measured, num, one, page, rows


@figure("q2-12-reference-with-its-own-bar", size=(FULL, 2.9), kind="graph",
        alt="Four rows with an energy axis from minus 25 to 15 kJ/mol. Methanol: measured minus 21.3, computed minus 14.6, far outside the bar of 2.5. Ethyl acetate: measured minus 12.3, computed minus 15.7, a little outside. Acetone: measured minus 15.9, computed minus 14.7, inside. Ethane: measured 7.7, computed 10.3, at the end of the bar.")
def chart(c):
    page(c, FULL, 2.9)
    f = frame(c, (-26, 14), (0, 4), (3.2, 1.3, 13.2, 6.5))
    f.axes("", "", xticks=(-20, -10, 0, 10), xticklabels=[num(v, 0) for v in (-20, -10, 0, 10)], yticks=(), grid=True, over=0)
    lines(c, 8.2, 0.4, "energy of the step from the gas into water, kJ/mol")
    u = 0.6 * KCAL
    for i, n in enumerate(("methanol", "ethyl acetate", "acetone", "ethane")):
        r, y = one(n), 3.5 - i
        assert (abs(r["d"]) > u) == (n != "acetone"), n
        c.polygon([f(r["measured"] - u, y - 0.2), f(r["measured"] + u, y - 0.2), f(r["measured"] + u, y + 0.2), f(r["measured"] - u, y + 0.2)], color=None, fill="#D1D5DB")
        measured(c, f(r["measured"], y))
        computed(c, f(r["computed"], y), FORCE)
        c.text((0.15, f(0, y)[1]), STRUT + n, pos="right", gap=0)
    measured(c, (3.6, 6.95))
    c.text((3.8, 6.95), STRUT + "measured, with its bar", pos="right", gap=0)
    computed(c, (9.0, 6.95), FORCE)
    c.text((9.2, 6.95), STRUT + "computed", pos="right", gap=0)
