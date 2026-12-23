"""Q1, Chapter 7, fig:gue-problem-machine. The circle of a net that learns, and the invented energies of six rounds."""

from _q1_07 import FULL, INK, SQUARE, TOTAL, frame, math, page, text

from chb.figlib import figure

H = 2.9
ROWS = ((1, -2.710, 0.010), (10, -2.852, 0.005), (100, -2.889, 0.002), (1000, -2.9012, 0.0010), (3000, -2.9044, 0.0006), (10000, -2.9035, 0.0002))
EXACT = -2.9037
assert [e < EXACT for _, e, _ in ROWS] == [False] * 4 + [True, False] and all(EXACT > e - 2 * s for _, e, s in ROWS[4:]) and round((EXACT - ROWS[4][1]) / ROWS[4][2], 1) == 1.2


@figure("q1-07-problem-learning-machine", size=(FULL, H), kind="graph",
        alt="Left: three boxes in a circle of arrows: knobs, samples, energy. Right: six energies against the round on a logarithmic scale. They fall from minus 2.71 toward a line at minus 2.9037. An enlarged strip shows the last three "
            "with error bars: the one of round 3000 lies a little under the line.")
def machine(c):
    page(c, FULL, H)
    mid, r = (2.35, 3.7), 1.55
    spots = [(mid[0] + 1.05 * r * math.cos(math.radians(a)), mid[1] + r * math.sin(math.radians(a))) for a in (90, -30, 210)]
    for (x, y), one in zip(spots, ("knobs", "samples", "energy")):
        c.rounded_rect(x - 0.78, y - 0.36, x + 0.78, y + 0.36, 0.12, color=TOTAL, width=1.0)
        text(c, x, y, one, INK)
    for a, b in ((58, 0), (-62, -118), (180, 122)):
        pts = [(mid[0] + 1.05 * r * math.cos(math.radians(a + (b - a) * k / 24)), mid[1] + r * math.sin(math.radians(a + (b - a) * k / 24))) for k in range(25)]
        c.path(pts[:-1], color=INK, width=1.0)
        c.arrow(pts[-3], pts[-1], color=INK, width=1.0)
    f = frame(c, (-0.3, 4.3), (-2.93, -2.69), (6.3, 1.1, 9.2, 6.4))
    f.axes("", r"E/E_\mathrm{h}", xticks=[0, 1, 2, 3, 4], xticklabels=["1", "", "100", "", "10,000"], yticks=[-2.9, -2.8, -2.7], yticklabels=["−2.90", "−2.80", "−2.70"], over=0.2)
    g = frame(c, (2.7, 4.3), (-2.9055, -2.8995), (10.9, 1.1, 13.1, 6.4))
    g.axes("", "", xticks=[3, 4], xticklabels=["1000", "10,000"], yticks=[-2.904, -2.902, -2.9], yticklabels=["−2.904", "−2.902", "−2.900"], over=0.0)
    for h, rows, x0, x1 in ((f, ROWS, -0.3, 4.3), (g, ROWS[3:], 2.7, 4.3)):
        c.segment(h(x0, EXACT), h(x1, EXACT), color=TOTAL, width=1.3, dash="dashed")
        for n, e, s in rows:
            x = math.log10(n)
            c.segment(h(x, e - s), h(x, e + s), color=SQUARE, width=1.3)
            c.point(h(x, e), color=SQUARE, r=2.5)
    text(c, 7.75, 0.35, "round", INK)
    text(c, 12.0, 0.35, "round", INK)
    text(c, 12.0, 6.75, "enlarged", INK)
