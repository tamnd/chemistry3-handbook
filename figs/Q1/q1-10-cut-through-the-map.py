"""Q1, Chapter 10, fig:ion-cut. A line across the map and the density along it, for the sum and for half of each atom."""

from _q1_10 import BEST, FULL, GREY, INK, ION, LEVELS, SQUARE, TOTAL, cloud_map, figure, frame, np, page, proton, text

H = 2.8
K = 0.72
AT = 0.4                                                          # bohr, where the moving figure starts
NEW, OLD = ION.cloud("sum", BEST), ION.cloud("half", BEST)


@figure("q1-10-cut-through-the-map", size=(FULL, H), kind="graph",
        alt="Left, the map of the sum with an upright line across it, a little to the right of the middle. Right, the density along this line: a full curve for the sum and a lower dashed curve for half of each atom, both highest at the axis.")
def cut(c):
    page(c, FULL, H)
    x, y = 3.6, 3.6
    cloud_map(c, (x, y), K, NEW, levels=LEVELS[1:], box=(-4.8, 4.8, -4, 4))
    for s, n in ((-1, "A"), (1, "B")):
        proton(c, x + s * K * BEST / 2, y, 0.1)
        text(c, x + s * K * BEST / 2, y - 0.1, n, pos="below", gap=1)
    c.segment((x + K * AT, y - 2.7), (x + K * AT, y + 2.7), color=INK, width=1.6)
    text(c, x + K * AT, y + 2.7, "the line", pos="above", gap=2)
    f = frame(c, (-3.6, 3.6), (0, 0.05), (7.5, 1.35, 12.5, 5.6))
    r = np.linspace(-3.6, 3.6, 181)
    for d, col, dash, w in ((OLD, GREY, "dashed", 1.5), (NEW, SQUARE, "solid", 1.9)):
        c.path(f.pts(r, d(0 * r + AT, np.abs(r))), color=col, width=w, dash=dash)
    c.segment(f(-3.6, 0), f(3.6, 0), color=INK, width=0.6)
    c.segment(f(0, 0), f(0, 0.05), color=INK, width=0.5)
    for v in (0.02, 0.04):
        c.segment(f(-3.6, v), f(3.6, v), color="light", width=0.4)
        c.label(f(3.6, v), f"{v:g}", pos="right", gap=2, size="footnotesize")
    text(c, 10.0, 5.95, "density on the line", size="small")
    text(c, *f(1.35, float(NEW(np.array([AT]), np.array([1.35]))[0])), "sum", SQUARE, "above right", gap=3)
    text(c, 7.5, 0.95, "one edge of the map", pos="right", gap=0)
    text(c, 12.5, 0.5, "the other edge", pos="left", gap=0)
    text(c, 7.4, 4.75, "dashed: half", "#4B5563", "right", gap=0)
    text(c, 7.4, 4.35, "of each atom", "#4B5563", "right", gap=0)
    assert TOTAL and len(r) == 181
