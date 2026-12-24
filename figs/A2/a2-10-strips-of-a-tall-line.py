"""A2, Chapter 10, fig:crs-strips. Two cuts through the measured HMBC map: under the tall CH3 and beside it."""

from _a2_10 import CARBON, CARBONS, FULL, GREY, HMBC, STRUT, WRONG, figure, page, rows

TOP = 300


@figure("a2-10-strips-of-a-tall-line", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two curves over the carbon shift from 160 to 10 ppm, with the height in units of the noise. The upper one, at the proton shift 1.28, has the true "
            "spots A, D, E, F and I, of which A, E and F are cut at 300, and between them many false ones: 75 at 153.3, 73 at 136.0 and 93 at 76.0. "
            "The lower one, at 0.95, is flat.")
def strips(c):
    page(c, FULL, 3.4)
    x0, x1 = 1.45, 13.2
    data = [(float(r["down_ppm"]), float(r["height_at_1.284"]), float(r["height_at_0.95"])) for r in rows("cuts-1138.csv")]

    def x(v):
        return x0 + (160 - v) / 150 * (x1 - x0)

    for base, high, k, ticks in ((2.75, 4.6, 1, (0, 100, 200, 300)), (1.3, 0.92, 2, (0,))):
        c.segment((x0, base), (x1, base), color=GREY, width=0.5)
        c.segment((x0, base), (x0, base + high), color="ink", width=0.8)
        for t in ticks:
            y = base + 4.6 * t / TOP
            c.tick((x0, y), (1, 0), length=5)
            c.label((x0, y), str(t), pos="left", size="footnotesize", gap=3.4, tick=True)
        c.path([(x(r[0]), base + 4.6 * min(r[k], TOP) / TOP) for r in data if 10 <= r[0] <= 160], color=HMBC, width=0.9)
    for n in "ADEFI":
        cut = n in "AEF"
        c.text((x(CARBONS[n]), 7.62 if cut else 7.05), STRUT + n, color=CARBON)
    for v, h in ((153.33, 75.2), (135.99, 72.7), (81.61, 70.3)):
        c.text((x(v), 2.75 + 4.6 * h / TOP + 0.28), STRUT + "?", color=WRONG)
    c.text((13.2, 8.2), STRUT + r"at 1.28 ppm, under the tall CH$_3$ i", pos="left", gap=0, color="mutedtext")
    c.text((8.9, 1.85), STRUT + "at 0.95 ppm, where no proton is", color="mutedtext")
    for t in range(160, 9, -20):
        c.tick((x(t), 1.3), (0, 1), length=5)
        c.label((x(t), 1.3), str(t), pos="below", size="footnotesize", gap=3.4, tick=True)
    c.text(((x0 + x1) / 2, 0.35), STRUT + "carbon shift in ppm")
    c.text((0.15, 8.2), STRUT + "height, noise = 1", pos="right", gap=0)
