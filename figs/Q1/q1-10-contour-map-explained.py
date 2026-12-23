"""Q1, Chapter 10, fig:ion-contours. The density of the sum along the axis, and the same cloud as a map with lines."""

from _q1_10 import BEST, FULL, GREY, INK, ION, LEVELS, SQUARE, area, cloud_map, cut, figure, frame, np, page, proton, text

H = 3.6
K = 1.0                                                           # cm for a bohr
D = ION.cloud("sum", BEST)
assert abs(cut(D, BEST / 2) - 0.128) < 5e-4


@figure("q1-10-contour-map-explained", size=(FULL, H), kind="graph",
        alt="Top: the density along the line through the protons, two sharp peaks with a saddle between them, cut by horizontal lines at 0.12, 0.06, 0.03 and 0.015. Thin lines go straight down from each cut to a map. Bottom: the map with one closed line for each height; the inner lines are small rings at the two protons and the outer ones go round both.")
def contours(c):
    page(c, FULL, H)
    x0, y0 = 7.3, 2.45
    f = frame(c, (-4.6, 4.6), (0, 0.14), (x0 - 4.6 * K, 5.45, x0 + 4.6 * K, 8.4))
    zs = np.unique(np.concatenate([np.linspace(-4.6, 4.6, 461), [-BEST / 2, BEST / 2]]))
    ys = D(zs, 0 * zs + 1e-9)
    area(c, [f(-4.6, 0), *f.pts(zs, ys), f(4.6, 0)], SQUARE, 0.85)
    c.path(f.pts(zs, ys), color=SQUARE, width=1.8)
    c.segment(f(-4.6, 0), f(4.6, 0), color=INK, width=0.6)
    for v in LEVELS[1:5]:
        c.segment(f(-4.6, v), f(4.6, v), color=GREY, width=0.6)
        c.label(f(-4.6, v), f"{v:g}", pos="left", gap=3, size="footnotesize")
        for i in range(len(zs) - 1):
            if (ys[i] - v) * (ys[i + 1] - v) < 0:
                z = zs[i] + (zs[i + 1] - zs[i]) * (v - ys[i]) / (ys[i + 1] - ys[i])
                c.segment(f(z, v), (x0 + K * z, y0), color=GREY, width=0.45, dash="dashed")
    cloud_map(c, (x0, y0), K, D, levels=LEVELS[1:])
    for s, n in ((-1, "A"), (1, "B")):
        proton(c, x0 + s * K * BEST / 2, y0, 0.11)
        text(c, x0 + s * K * BEST / 2, y0 - 0.1, n, pos="below", gap=1)
    text(c, 0.2, 7.35, "density", SQUARE, "right", gap=0)
    text(c, 0.2, 6.95, "along", pos="right", gap=0)
    text(c, 0.2, 6.55, "the line", pos="right", gap=0)
    text(c, 0.2, 2.65, "the map", SQUARE, "right", gap=0)
    text(c, 0.2, 2.25, "from above", pos="right", gap=0)
