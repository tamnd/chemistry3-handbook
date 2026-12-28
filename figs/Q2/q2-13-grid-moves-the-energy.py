"""Q2, Chapter 13, fig:aga-grid. How far the energy of alanine lies from the energy with the densest grid, for three functionals."""
import math

from _q2_13 import FULL, HYBRID, INK, SLOPE, WAVE, figure, frame, grid, lines, moves, page

KJ = 2625.4996
LEVELS = range(6)
SERIES = (("r2SCAN", "r2scan", WAVE), ("PBE", "pbe", SLOPE), ("B3LYP", "b3lyp", HYBRID))
FAR = {f: [KJ * abs(grid(f)[k] - grid(f)[8]) for k in LEVELS] for _, f, _ in SERIES}
GAP = {k: KJ * (grid(shape="b")[k] - grid()[k]) for k in (*LEVELS, 8)}
print({f: [round(x, 4) for x in v] for f, v in FAR.items()}, {k: round(v, 3) for k, v in GAP.items()})
print("turned", [round(KJ * (grid(turned=1)[k] - grid()[k]), 5) for k in LEVELS])


@figure("q2-13-grid-moves-the-energy", size=(FULL, 3.0), kind="graph", alt="TODO")
def chart(c):
    page(c, FULL, 3.0)
    f = frame(c, (-0.4, 5.9), (-4.3, 1.3), (1.9, 1.3, 13.0, 6.9))
    f.axes("", "", xticks=(), yticks=(), over=0)
    for k in range(-4, 2):
        c.segment(f(-0.4, k), f(5.9, k), color="light", width=0.7)
        lines(c, 1.75, f(0, k)[1], {1: "10", 0: "1", -1: "0.1", -2: "0.01", -3: "0.001", -4: "0.0001"}[k], pos="left", size="footnotesize")
    c.segment(f(-0.4, -1), f(5.9, -1), color=INK, width=1.1, dash="dashed")
    lines(c, 12.9, f(0, -1)[1] + 0.28, "the digit that you print", pos="left", size="footnotesize")
    for n, (words, name, col) in enumerate(SERIES):
        pts = [(k, max(math.log10(max(x, 1e-9)), -4.2)) for k, x in zip(LEVELS, FAR[name], strict=True)]
        c.path([f(*p) for p in pts], color=col, width=1.2)
        for p in pts:
            c.point(f(*p), color=col, hollow=True, r=2.5)
        lines(c, 12.8, 6.7 - 0.5 * n, words, pos="left", color=col, size="footnotesize")
    points = {int(r["level"]): int(r["points"]) for r in moves(what="grid", functional="b3lyp", shape="a", turned=0)}
    for k in LEVELS:
        lines(c, f(k, 0)[0], 0.95, f"level {k}", size="footnotesize")
        lines(c, f(k, 0)[0], 0.45, f"{round(points[k], -3):,}".replace(",", r"\,"), color="muted", size="footnotesize")
    lines(c, 0.2, 7.35, "distance from the densest grid, kJ/mol", pos="right", size="footnotesize")
    lines(c, 0.85, 0.45, "points", color="muted", size="footnotesize")
