"""Q2, Chapter 8, fig:sur-two-parts-of-the-sum. The electric part and the first-layer part of ten molecules with SMD, from data/Q2/hydration-12."""
from _q2_08 import FORCE, FULL, HYBRID, INK, TEN, bar, figure, frame, lines, num, page, rows


@figure("q2-08-two-parts-of-the-sum", size=(FULL, 3.5), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.5)
    d = {r["molecule"]: [float(r[k + "_kJ_per_mol"]) for k in ("electric", "first_layer", "sum")] for r in rows("Q2", "hydration-12", "extract", "models.csv") if r["model"] == "SMD"}
    f = frame(c, (-50, 20), (0, 10), (3.0, 1.2, 12.9, 8.0))
    f.axes("", "", xticks=(-50, -40, -30, -20, -10, 0, 10, 20), yticks=(), over=0)
    c.segment(f(0, 0), f(0, 10), color="muted", width=0.8)
    for i, n in enumerate(TEN):
        y = 9.5 - i
        e, a, s = d[n]
        print(n, e, a, s)
        bar(c, *f(min(0, e), y + 0.02), *f(max(0, e), y + 0.32), HYBRID)
        bar(c, *f(min(0, a), y - 0.32), *f(max(0, a), y - 0.02), FORCE)
        c.point(f(s, y), color=INK, hollow=True, r=2.4)
        c.text((2.8, f(0, y)[1]), r"\strut " + n, pos="left", gap=0)
    lines(c, 7.95, 0.4, "kJ/mol")
    lines(c, 0.2, 8.5, "electric part", pos="right", color=HYBRID)
    lines(c, 3.2, 8.5, "first-layer part", pos="right", color=FORCE)
    c.point((6.8, 8.5), color=INK, hollow=True, r=2.4)
    lines(c, 7.0, 8.5, "sum", pos="right")
