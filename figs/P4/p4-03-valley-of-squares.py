"""P4, Chapter 3, fig:hon-valley-of-squares. Lines of equal Q in the map of k and c0 for run 26."""

from _p4_03 import C26, FORWARD, FULL, HIDDEN, NOTE2, T26, frame, lines, page, ring, tint, valley

from chb.figlib import FILL, figure

C0, K = NOTE2.b
assert f"{K:.4f}" == "0.0914" and round(C0, 1) == 339.8


@figure("p4-03-valley-of-squares", size=(FULL, 2.7), kind="graph",
        alt="A map with k across and c0 upwards. Five long closed lines lie inside each other at a slant, from lower left to upper right, for Q "
            "equal to 10, 30, 100, 200 and 300. A cross in the middle marks the lowest place, k 0.0914 and c0 339.8.")
def valley_map(c):
    page(c, FULL, 2.7)
    f = frame(c, (0.0832, 0.1002), (321, 362), (1.35, 0.95, 11.0, 6.1))
    f.axes("k", "c_0", "1/min", "mmHg", xticks=(0.086, 0.088, 0.090, 0.092, 0.094, 0.096), yticks=(330, 340, 350), over=0.25,
           xticklabels=("0.086", "0.088", "0.090", "0.092", "0.094", "0.096"))
    for level, shade in ((300, 0.86), (200, 0.78), (100, 0.68), (30, 0.55), (10, 0.35)):
        pts = [tuple(f(*p)) for p in ring(T26, C26, level, 0.082, 0.102)]
        c.path(pts, closed=True, color=HIDDEN, width=0.7, fill=tint(HIDDEN, shade), layer=FILL)
    for level, k in ((300, 0.0868),):
        top = valley(T26, C26, k, level)[0][1]
        c.label(f(k, top), str(level), pos="above", gap=2, color=HIDDEN)
    x, y = f(K, C0)
    c.segment((x - 0.14, y), (x + 0.14, y), width=1.4)
    c.segment((x, y - 0.14), (x, y + 0.14), width=1.4)
    lines(c, *f(0.0941, 332.6), "lowest place:", color=FORWARD)
    c.label(f(0.0941, 329.9), "Q = 2.8\\ \\mathrm{mmHg}^2", pos="right", gap=0, color=FORWARD)
    c.arrow(f(0.0939, 332.6), (x + 0.18, y - 0.18), color=FORWARD, width=0.9)
