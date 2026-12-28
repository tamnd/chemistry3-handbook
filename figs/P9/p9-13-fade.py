"""Figures of P9 Chapter 13, Section 3 and its problem: the print, the curtain, the strips and three papers."""

from _p9_lgt import (
    CABBAGE,
    ELECTRON,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    RED,
    STAR,
    Plot,
    bold,
    figure,
    hue,
    np,
    page,
    table,
    tint,
    words,
)


@figure("p9-13-leaf-on-a-print", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left: a sheet of violet paper with a dark leaf on it. In the middle an arrow with the words: days of daylight. Right: the leaf is gone, the sheet is pale, and the shape of the leaf stands on it in the old violet colour.")
def leaf(c):
    """P9, Chapter 13, fig:lgt-leaf."""
    page(c, FULL, 2.4)
    t = np.linspace(0, np.pi, 40)
    half = 0.85 * np.sin(t) ** 0.8 * (1 - 0.25 * np.cos(t))
    ys = 1.6 + 3.4 * t / np.pi
    for x0, sheet, shape, line in ((0.4, tint(CABBAGE, 0.35), "#3F6B34", "#22401B"), (8.4, tint(CABBAGE, 0.88), tint(CABBAGE, 0.35), tint(CABBAGE, 0.35))):
        c.polygon([(x0, 0.95), (x0 + 4.6, 0.95), (x0 + 4.6, 5.6), (x0, 5.6)], fill=sheet, color=INK, width=1.0, layer=FILL)
        m = x0 + 2.3
        c.polygon([(m + h, y) for h, y in zip(half, ys, strict=True)] + [(m - h, y) for h, y in zip(half[::-1], ys[::-1], strict=True)], fill=shape, color=line, width=0.8)
        c.segment((m, 1.2), (m, 1.65), color=line, width=2.4)
        if x0 < 1:
            c.segment((m, 1.6), (m, 4.8), color="#C6DDBB", width=1.0)
            for k in range(5):
                y, w = 2.0 + 0.5 * k, (0.42, 0.58, 0.6, 0.48, 0.28)[k]
                for s in (-1, 1):
                    c.segment((m, y), (m + s * w, y + 0.36), color="#C6DDBB", width=0.8)
    c.arrow((5.4, 3.3), (8.0, 3.3), color=STAR, width=2.0)
    words(c, 6.7, 3.75, "days of")
    words(c, 6.7, 2.8, "daylight")
    words(c, 2.7, 0.45, "a leaf on coloured paper")
    words(c, 10.7, 0.45, "the leaf is gone, its shade stays")


@figure("p9-13-why-a-curtain-fades", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A graph of the share of the dye that is left, from 0 to 1, against days from 1 to 11. Filled dots in the light at days 1, 5 and 10: 1, 0.60 and 0.52. Filled dots in the dark: 1, 0.78 and 0.66. Two falling curves, the one for the dark above the one for the light, with a shaded band between them. At day 5 both dots lie below their curves, and at day 10 they lie on them.")
def fades(c):
    """P9, Chapter 13, fig:lgt-fades. Dots: data/E3/red-cabbage-ten-days, rows P13 and P14. Curves: the rate constants of the authors from day 1 on."""
    page(c, FULL, 2.8)
    rows = {r["sample"]: r for r in table("E3", "red-cabbage-ten-days", "extract", "amounts.csv")}
    f = Plot(c, (1.6, 1.1, 10.2, 6.4), (0, 11), (0, 1.05))
    f.axes(xticks=(1, 5, 10), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="day", ylabel="share of the dye that is left")
    d = np.linspace(1, 11, 80)
    curves = {}
    for name, color, k in (("P14", INK, 0.046), ("P13", STAR, 0.073)):
        r = rows[name]
        assert float(r["k_per_day"]) == k
        curves[name] = np.exp(-k * (d - 1))
        y = [float(r[f"day_{n}"]) / float(r["day_1"]) for n in (1, 5, 10)]
        assert [round(v, 2) for v in y] == ([1.0, 0.6, 0.52] if name == "P13" else [1.0, 0.78, 0.66])
        f.points(d, curves[name], color=color, width=1.6)
        f.dots([1, 5, 10], y, r=2.6, color=color)
    band = [f.at(a, b) for a, b in zip(d, curves["P14"], strict=True)] + [f.at(a, b) for a, b in zip(d[::-1], curves["P13"][::-1], strict=True)]
    c.polygon(band, fill=tint(STAR, 0.82), color=None, layer=FILL)
    top, low = curves["P14"][-1], curves["P13"][-1]
    words(c, 10.45, f.at(11, top)[1] + 0.1, "in the dark", pos="right")
    words(c, 10.45, f.at(11, low)[1] - 0.1, "in the light", pos="right", color=STAR)
    words(c, 10.45, f.at(11, (top + low) / 2)[1], "the light's part", pos="right", color=STAR, size=FINE)
    words(c, 10.45, 5.9, "dots: measured", pos="right", color=GREY, size=FINE)
    words(c, 10.45, 5.45, "curves: model", pos="right", color=GREY, size=FINE)


@figure("p9-13-check-who-faded", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Four strips of red cloth. A: a drawer, dark, in air, dark red. B: a window with clear glass, in air, pale pink. C: a window with red glass, in air, red and a little paler than A. D: a window, in a jar without air, dark red.")
def who(c):
    """P9, Chapter 13, fig:lgt-check-who. The shades are invented."""
    page(c, FULL, 2.3)
    for k, (s, place, air, shade) in enumerate((("A", "in a drawer, dark", "air", 0.08), ("B", "behind clear glass", "air", 0.78), ("C", "behind red glass", "air", 0.3), ("D", "behind clear glass", "no air", 0.1))):
        x = 0.25 + 3.4 * k
        words(c, x + 1.4, 5.4, bold(s))
        c.polygon([(x + 0.2, 1.7), (x + 2.6, 1.7), (x + 2.6, 5.0), (x + 0.2, 5.0)], fill=tint(RED, shade), color=INK, width=0.8, layer=FILL)
        for j in range(1, 8):
            c.segment((x + 0.2 + 0.3 * j, 1.7), (x + 0.2 + 0.3 * j, 5.0), color=tint(RED, max(0.0, shade - 0.08)), width=0.6)
        words(c, x + 1.4, 1.15, place)
        words(c, x + 1.4, 0.55, air, color=ELECTRON if air == "no air" else GREY)


@figure("p9-13-problem-fading-table", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph of the colour that is left in percent against days from 0 to 20, with open rings at days 0, 5, 10 and 20. In the box: 100, 95, 90, 82. Behind red glass: 100, 93, 87, 76. Behind clear glass: 100, 74, 55, 30. A curve runs through each set.")
def papers(c):
    """P9, Chapter 13, fig:lgt-problem-fading. Invented; k = 0.010, 0.014 and 0.060 for a day."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.6, 1.1, 10.0, 6.1), (0, 21), (0, 105))
    f.axes(xticks=(0, 5, 10, 15, 20), yticks=(0, 20, 40, 60, 80, 100), xlabel="day", ylabel="colour that is left, percent")
    days = np.array([0, 5, 10, 20])
    for k, want, color, s, up in ((0.010, (100, 95, 90, 82), INK, "in the box", 0.12), (0.014, (100, 93, 87, 76), RED, "behind red glass", -0.12), (0.060, (100, 74, 55, 30), hue(470), "behind clear glass", 0)):
        y = np.round(100 * np.exp(-k * days))
        assert tuple(int(v) for v in y) == want
        t = np.linspace(0, 21, 80)
        f.points(t, 100 * np.exp(-k * t), color=color, width=1.5)
        f.dots(days, y, r=2.6, color=color, hollow=True)
        words(c, 10.2, f.at(21, 100 * np.exp(-k * 21))[1] + up, s, pos="right", color=color)


