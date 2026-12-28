"""Q2, Chapter 8, fig:sur-dipole-grows. Dipole moments in the gas and in a smooth water, from data/Q2/hydration-12."""
from _q2_08 import FULL, HYBRID, INK, computed, figure, frame, lines, num, page, rows

WHICH = ["dimethyl ether", "methanol", "ethanol", "ethanal", "acetone", "acetamide"]


@figure("q2-08-dipole-grows", size=(FULL, 2.9), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 2.9)
    d = {r["molecule"]: (float(r["gas_D"]), float(r["in_the_body_D"])) for r in rows("Q2", "hydration-12", "extract", "dipoles.csv")}
    order = sorted(WHICH, key=lambda n: d[n][0])
    f = frame(c, (0, 6.5), (0, 6), (3.0, 1.2, 12.9, 6.6))
    f.axes("", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(), over=0)
    for i, n in enumerate(order):
        g, w = d[n]
        y = 5.5 - i
        print(n, g, w, "%.0f percent" % (100 * (w / g - 1)))
        c.arrow(f(g + 0.12, y), f(w - 0.1, y), color=HYBRID, width=1.4)
        c.point(f(g, y), color="muted", hollow=True, r=2.6)
        computed(c, f(w, y), HYBRID, r=2.6)
        c.text(f(0, y), r"\strut " + n, pos="left", gap=5)
        c.text(f(g, y), r"\strut " + num(g, 1), pos="left", gap=4, color="muted")
        c.text(f(w, y), r"\strut " + num(w, 1), pos="right", gap=4, color=HYBRID)
    lines(c, 7.95, 0.4, "dipole moment in debye")
    c.point((8.3, 7.0), color="muted", hollow=True, r=2.6)
    lines(c, 8.5, 7.0, "in the gas", pos="right", color="muted")
    computed(c, (10.6, 7.0), HYBRID, r=2.6)
    lines(c, 10.8, 7.0, "in the body", pos="right", color=HYBRID)
