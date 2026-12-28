"""P9, Chapter 3: graphs with invented bands. The heights and places that the text or a solution uses are asserted here."""

from _p9_glo import (
    FILL,
    FULL,
    GLOW,
    GREY,
    INK,
    LIGHT,
    PALE,
    STAR,
    Plot,
    band,
    bold,
    figure,
    hue,
    math,
    np,
    one,
    page,
    shade,
    thousands,
    tint,
    words,
)

COLOURS = "real"

IN, OUT = 1.1, 2.4


def hill(x, top, wide):
    return np.exp(-((np.asarray(x, float) - top) ** 2) / (2 * wide**2))


def bar(c, x0, y0, x1, y1, color, k=0.6):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(color, k), color=color, width=1.0, layer=FILL)


@figure("p9-03-shift-in-two-units", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two bar charts for a glow that is shifted by the same amount from light of 300, 400, 500 and 700 nanometres. In wavenumbers all four bars are 1,500. In nanometres they are 14, 26, 41 and 82.")
def units(c):
    """P9, Chapter 3, fig:glo-two-units."""
    page(c, FULL, 2.6)
    places = (300, 400, 500, 700)
    shift = [1e7 / (1e7 / nm - 1500) - nm for nm in places]
    assert [round(s) for s in shift] == [14, 26, 41, 82]
    f = Plot(c, (1.4, 1.3, 6.3, 5.3), (0, 4), (0, 2000))
    f.axes(yticks=(0, 500, 1000, 1500), fy=thousands, ylabel="shift, cm$^{-1}$")
    g = Plot(c, (8.2, 1.3, 13.1, 5.3), (0, 4), (0, 100))
    g.axes(yticks=(0, 20, 40, 60, 80), ylabel="the same shift, nm")
    for k, (nm, s) in enumerate(zip(places, shift, strict=True)):
        for p, v, t in ((f, 1500, "1,500"), (g, s, f"{s:.0f}")):
            a, b = p.at(k + 0.18, 0), p.at(k + 0.82, v)
            bar(c, *a, *b, hue(nm))
            words(c, (a[0] + b[0]) / 2, b[1] + 0.27, t)
            words(c, (a[0] + b[0]) / 2, 1.0, str(nm), size="footnotesize", tick=True)
    for p in (f, g):
        words(c, (p.frame[0] + p.frame[2]) / 2, 0.45, "light that goes in, nm")


@figure("p9-03-check-shift", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two pairs of bands on an axis of wavelengths from 360 to 720 nanometres. For dye A the way in has its top at 400 and the way out at 430. For dye B the way in has its top at 620 and the way out at 660.")
def shift(c):
    """P9, Chapter 3, fig:glo-check-shift."""
    page(c, FULL, 2.3)
    f = Plot(c, (0.7, 1.3, 13.0, 4.7), (360, 720), (0, 1.08))
    f.axes(xticks=(360, 400, 440, 480, 520, 560, 600, 640, 680, 720), xlabel="wavelength, nm", left=False)
    x = np.linspace(360, 720, 900)
    for name, a, b, w in (("dye A", 400, 430, 9), ("dye B", 620, 660, 13)):
        f.points(x, hill(x, a, w), color=hue(a), width=IN)
        f.points(x, hill(x, b, w), color=hue(b), width=OUT)
        for v in (a, b):
            f.upright(v, 0, 1, width=0.7)
        words(c, f.at((a + b) / 2, 0)[0], 5.15, bold(name))
    assert round(1e7 / 400 - 1e7 / 430) == 1744 and round(1e7 / 620 - 1e7 / 660) == 978


@figure("p9-03-where-the-mirror-breaks", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Four sketches with a thin curve for the way in and a thick curve for the way out. First, a smooth way in and a glow with fine steps. Second, a way in with two bands and a glow that mirrors only the first. "
            "Third, a glow that is far from the way in. Fourth, a way in with steps and a broad smooth glow far to the red.")
def breaks(c):
    """P9, Chapter 3, fig:glo-mirror-breaks. Invented curves."""
    page(c, FULL, 3.5)
    x = np.linspace(9000, 32000, 900)
    normal = one(band(x, 20000, 1300, 0.9))
    back = one(band(x, 20000, 1300, 0.9, side=-1))
    cases = (("the shape changes", one(hill(x, 23200, 1500)), one(band(x, 20000, 1300, 1.2, side=-1, wide=260))),
             ("two states absorb", one(normal + 0.8 * hill(x, 28000, 1300)), back),
             ("something leaves", one(hill(x, 25300, 1300)), one(hill(x, 19600, 900))),
             ("a second one joins", normal, one(hill(x, 14200, 1500))))
    for k, (name, a, b) in enumerate(cases):
        x0, y0 = 0.4 + 6.7 * (k % 2), 5.0 if k < 2 else 0.95
        f = Plot(c, (x0, y0, x0 + 6.1, y0 + 2.6), (9000, 32000), (0, 1.08))
        f.axes(left=False)
        shade(c, f, x, b, GLOW, 0.88)
        f.points(x, a, color=LIGHT, width=IN)
        f.points(x, b, color=GLOW, width=OUT)
        words(c, x0 + 3.05, y0 + 3.1, bold(name))
        if k > 1:
            c.arrow((x0 + 3.9, y0 - 0.45), (x0 + 6.0, y0 - 0.45), color=GREY, width=1.0)
            words(c, x0 + 3.7, y0 - 0.45, "energy", pos="left", color=GREY)
    words(c, 1.0, 5.0 + 1.9, "out", color=GLOW)
    words(c, 5.4, 5.0 + 1.9, "in", color=LIGHT)


@figure("p9-03-check-draw-the-glow", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Four curves under each other on one axis of wavenumbers from 14,000 to 26,000. Above, an absorption that begins with a line at 20,000 and has weaker lines at 21,300 and 22,600. Curve 1 has its first line at 17,400 and weaker ones to the right of it. "
            "Curve 2 has its first line at 20,000 and weaker ones to the left. Curve 3 has its first line at 18,000 and weaker ones to the left.")
def draw(c):
    """P9, Chapter 3, fig:glo-check-glow."""
    page(c, FULL, 3.6)
    x = np.linspace(14000, 26000, 1000)
    kind = {"wide": 300}
    rows = (("absorption", band(x, 20000, 1300, 0.8, **kind), LIGHT, IN + 0.3), ("1", band(x, 17400, 1300, 0.8, **kind), GLOW, OUT),
            ("2", band(x, 20000, 1300, 0.8, side=-1, **kind), GLOW, OUT), ("3", band(x, 18000, 1300, 0.8, side=-1, **kind), GLOW, OUT))
    for k, (name, y, color, w) in enumerate(rows):
        y0 = 7.05 - 1.92 * k
        f = Plot(c, (0.8, y0, 13.0, y0 + 1.5), (14000, 26000), (0, 1.08))
        for v in range(14000, 26001, 1000):
            f.upright(v, color=PALE, width=0.4, dash="solid")
        f.axes(xticks=range(14000, 26001, 2000) if k == 3 else (), fx=thousands, xlabel="wavenumber, cm$^{-1}$" if k == 3 else "", left=False)
        f.points(x, one(y), color=color, width=w)
        words(c, 1.0, y0 + 1.15, bold(name), pos="right", color=color)


@figure("p9-03-check-two-lamps-one-dye", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Left: an absorption with the height 0.9 at 420 nanometres, where lamp B stands, and 0.3 at 340 nanometres, where lamp A stands. Right: four pairs of glows. In pair 1 both have one shape and place, and A is a third as high as B. "
            "In pair 2 both are equally high and A lies to the left of B. In pair 3 A is lower and lies to the left. In pair 4 both have one shape and place, and A is about a tenth as high.")
def lamps(c):
    """P9, Chapter 3, fig:glo-check-lamps."""
    page(c, FULL, 3.1)
    f = Plot(c, (0.9, 1.3, 5.7, 5.9), (300, 480), (0, 1.0))
    f.axes(xticks=(300, 340, 380, 420, 460), yticks=(0, 0.3, 0.6, 0.9), xlabel="light that goes in, nm", ylabel="absorption")
    a = lambda nm: 0.9 * hill(nm, 420, 20) + 0.3 * hill(nm, 336, 18) / hill(340, 336, 18)  # noqa: E731
    assert abs(a(340) - 0.3) < 0.005 and abs(a(420) - 0.9) < 0.005
    x = np.linspace(300, 480, 600)
    f.points(x, a(x), color=INK, width=1.6)
    for nm, name, color in ((340, "A", STAR), (420, "B", GLOW)):
        f.upright(nm, 0, float(a(nm)), color=color, width=1.3)
        c.point(f.at(nm, float(a(nm))), color=color, r=2.6)
        words(c, f.at(nm, 0)[0], f.at(0, float(a(nm)))[1] + 0.3, bold(name), color=color)
    u = np.linspace(430, 600, 500)
    shape = lambda top: 0.75 * hill(u, top, 14) + 0.45 * hill(u, top + 32, 20)  # noqa: E731
    pairs = ((1 / 3, 500), (1.0, 470), (1 / 3, 470), (0.1, 500))
    for k, (h, top) in enumerate(pairs):
        x0, y0 = 6.9 + 3.35 * (k % 2), 4.35 if k < 2 else 1.3
        g = Plot(c, (x0, y0, x0 + 2.9, y0 + 2.1), (430, 600), (0, 1.0))
        g.axes(xticks=(450, 500, 550) if k > 1 else (), left=False)
        g.points(u, shape(500), color=GLOW, width=2.2)
        g.points(u, h * shape(top), color=STAR, width=1.4)
        words(c, x0 + 0.1, y0 + 2.2, bold(str(k + 1)), pos="right")
        words(c, x0 + 2.2, y0 + 1.75, "B", color=GLOW)
        i = float(np.max(h * shape(top)))
        if h == 1.0:
            words(c, x0 + 0.35, y0 + 1.55, "A", color=STAR)
        else:
            words(c, g.at({500: 455, 470: 446}[top], 0)[0], y0 + 2.1 * i + 0.1, "A", color=STAR)
    words(c, 10.0, 0.52, "glow, nm")


@figure("p9-03-check-pale-or-dark", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two absorptions on a scale of tens from 1 to 100,000 litres per mole and centimetre. Both have their top at 20,000 per centimetre and the same width. The dark substance reaches 60,000 and the pale one 200.")
def pale(c):
    """P9, Chapter 3, fig:glo-check-pale."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.9, 1.3, 12.9, 5.8), (16000, 24000), (0, 5))
    for v in range(6):
        f.level(v, color=PALE, width=0.5, dash="solid")
    f.axes(xticks=range(16000, 24001, 2000), yticks=range(6), fx=thousands, fy=lambda v: thousands(10**v), xlabel="wavenumber, cm$^{-1}$", ylabel="molar absorption, L/(mol cm)")
    x = np.linspace(16000, 24000, 700)
    for top, name, color, w in ((60000, "dark", INK, 2.2), (200, "pale", STAR, 1.6)):
        y = np.log10(top * hill(x, 20000, 1100))
        m = y >= 0
        f.points(x[m], y[m], color=color, width=w)
        f.text(20000, math.log10(top) - 0.62, f"the {name} one, {thousands(top)}", color=color)


@figure("p9-03-two-liquids-two-colours", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three bands on an axis of wavelengths from 350 to 720 nanometres. The light goes in with the top at 420. The glow has its top at 480 in hexane and at 598 in ethanol.")
def liquids(c):
    """P9, Chapter 3, fig:glo-two-liquids. The places are measured, the shapes are a sketch."""
    page(c, FULL, 2.4)
    f = Plot(c, (0.7, 1.3, 13.0, 4.6), (350, 720), (0, 1.08))
    f.axes(xticks=(350, 400, 450, 500, 550, 600, 650, 700), xlabel="wavelength, nm (shapes are a sketch)", left=False)
    x = np.linspace(350, 720, 900)
    for nm, wide, w, name in ((420, 24, IN, "in, 420"), (480, 23, OUT, "out, hexane, 480"), (598, 38, OUT, "out, ethanol, 598")):
        y = hill(x, nm, wide)
        if w == OUT:
            shade(c, f, x, y, hue(nm), 0.85)
        f.points(x, y, color=hue(nm), width=w)
        words(c, f.at(nm - (6 if nm == 420 else 0), 0)[0] + (0.7 if nm == 480 else 0), 4.95, name, color=hue(nm))


@figure("p9-03-problem-which-glow", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Six small plots with one axis from 13,000 to 26,000 per centimetre. Above, the absorptions of A, B and C. A begins at 20,000 with its highest line. B begins at 20,000, and its second and third lines are the highest. C begins at 18,000. "
            "Below, glow 1 ends at 20,000 with lines that grow to the left. Glow 2 ends at 18,000. Glow 3 ends at 20,000 with its highest line.")
def which(c):
    """P9, Chapter 3, fig:glo-problem-which."""
    page(c, FULL, 3.4)
    x = np.linspace(13000, 26000, 700)
    dyes = {"A": (20000, 0.6), "B": (20000, 1.8), "C": (18000, 0.9)}
    order = (("1", "B"), ("2", "C"), ("3", "A"))
    for k, (up, (no, down)) in enumerate(zip("ABC", order, strict=True)):
        x0 = 0.5 + 4.4 * k
        for y0, key, side, color, w, name in ((5.0, up, 1, LIGHT, IN + 0.3, up), (1.3, down, -1, GLOW, OUT, no)):
            f = Plot(c, (x0, y0, x0 + 3.9, y0 + 2.4), (13000, 26000), (0, 1.08))
            for v in (14000, 16000, 18000, 20000, 22000, 24000):
                f.upright(v, color=PALE, width=0.5, dash="solid")
            zero, mean = dyes[key]
            f.points(x, one(band(x, zero, 1400, mean, side, wide=300)), color=color, width=w)
            f.axes(xticks=(14000, 18000, 22000), fx=thousands, left=False)
            words(c, x0 + (0.35 if side == 1 else 3.6), y0 + 2.1, bold(name), color=color)
    words(c, 6.85, 7.95, "ways in", color=LIGHT)
    words(c, 6.85, 4.02, "ways out", color=GLOW)
    words(c, 6.85, 0.42, "wavenumber, cm$^{-1}$")


@figure("p9-03-problem-three-lamps", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="An absorption against the wavelength from 260 to 520 nanometres. It is 0.50 at 300, 0.25 at 400 and 1.00 at 450 nanometres. Upright lines mark the three lamps.")
def three(c):
    """P9, Chapter 3, fig:glo-problem-lamps."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.1, 1.3, 13.0, 5.7), (260, 520), (0, 1.08))
    f.axes(xticks=(260, 300, 350, 400, 450, 500), yticks=(0, 0.25, 0.5, 0.75, 1), xlabel="wavelength, nm", ylabel="absorption")
    wide = 50 / math.sqrt(2 * math.log(4))
    a = lambda nm: hill(nm, 450, wide) + 0.5 * hill(nm, 300, 20)  # noqa: E731
    x = np.linspace(260, 520, 900)
    f.points(x, a(x), color=INK, width=1.7)
    for nm, h in ((300, 0.5), (400, 0.25), (450, 1.0)):
        assert abs(a(nm) - h) < 0.002
        f.level(h, 260, nm, color=PALE, width=0.8)
        f.upright(nm, 0, h, color=hue(nm), width=1.6, dash="solid")
        c.point(f.at(nm, h), color=hue(nm), r=2.6)


@figure("p9-03-problem-triangle-band", size=(4.77, 2.5), aspect="auto", kind="graph",
        alt="A band in the form of a triangle. It begins at 20,000 per centimetre, has its top of 40,000 litres per mole and centimetre at 22,000 and ends at 24,000.")
def triangle(c):
    """P9, Chapter 3, fig:glo-problem-triangle."""
    page(c, 4.77, 2.5)
    f = Plot(c, (1.6, 1.3, 11.7, 5.4), (19000, 25000), (0, 42000))
    for v in (10000, 20000, 30000, 40000):
        f.level(v, color=PALE, width=0.5, dash="solid")
    f.axes(xticks=range(19000, 25001, 1000), yticks=(0, 10000, 20000, 30000, 40000), fx=thousands, fy=thousands, xlabel="wavenumber, cm$^{-1}$", ylabel="molar absorption, L/(mol cm)")
    x, y = (20000, 22000, 24000), (0, 40000, 0)
    shade(c, f, x, y, LIGHT, 0.88)
    f.points(x, y, color=LIGHT, width=1.8)


@figure("p9-03-problem-moving-glow", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Six dots for the top of a glow against the time after the flash. It stands at 20,500 per centimetre at the start, falls quickly and then more slowly, and stays near 17,000 from 200 picoseconds on.")
def moving(c):
    """P9, Chapter 3, fig:glo-problem-moving."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.6, 1.3, 12.9, 5.7), (0, 420), (16500, 21000))
    for v in range(17000, 21001, 1000):
        f.level(v, color=PALE, width=0.5, dash="solid")
    f.axes(xticks=(0, 100, 200, 300, 400), yticks=range(17000, 21001, 1000), fy=thousands, xlabel="time after the flash, ps", ylabel="top of the glow, cm$^{-1}$")
    t = np.array([0, 25, 50, 100, 200, 400])
    y = np.array([20500, 19123, 18288, 17474, 17064, 17001])
    assert np.all(np.abs(17000 + 3500 * np.exp(-t / 50) - y) < 1)
    f.dots(t, y, r=3.2, color=GLOW, hollow=True)
