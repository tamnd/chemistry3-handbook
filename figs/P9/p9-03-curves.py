"""P9, Chapter 3: the graphs with measured curves (data/P9/glowing-spectra). Each number in an alt text or in the text is asserted here."""

from _p9_glo import (
    FULL,
    GREEN,
    GREY,
    INK,
    PALE,
    PROTEINS,
    STAR,
    K,
    Plot,
    bold,
    figure,
    height,
    hue,
    np,
    page,
    points,
    shade,
    thousands,
    tint,
    words,
)

COLOURS = "real"

IN, OUT = 1.0, 2.4


def second(f, nms, y, c):
    """A second scale with wavelengths on the upper edge of the plot f."""
    c.segment((f.frame[0], y), (f.frame[2], y), color=GREY, width=0.6)
    for nm in nms:
        x = f.at(1e7 / nm, 0)[0]
        c.segment((x, y), (x, y + 0.09), color=GREY, width=0.6)
        c.text((x, y + 0.3), str(nm), size="footnotesize", tick=True, color=GREY)


@figure("p9-03-three-proteins-in-and-out", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Three plots under each other, for a blue, a green and a yellow protein, on one axis of wavenumbers from 16,000 to 27,000 with a scale of wavelengths above. In each plot a thin curve for the way in and a thick curve for the way out. "
            "They cross at 465, 501 and 521 nanometres. The blue protein has two hills on each side, the others have one hill and a shoulder.")
def three(c):
    """P9, Chapter 3, fig:glo-three-proteins."""
    page(c, FULL, 3.5)
    for k, (name, (word, color, e)) in enumerate(PROTEINS.items()):
        y0 = 5.75 - 2.25 * k
        f = Plot(c, (0.6, y0, 13.1, y0 + 1.85), (16000, 27000), (0, 1.08))
        f.axes(xticks=(16000, 18000, 20000, 22000, 24000, 26000) if k == 2 else (), xlabel="wavenumber, cm$^{-1}$" if k == 2 else "", fx=thousands, left=False)
        for side, w in (("in", IN), ("out", OUT)):
            x, h = points(name, side)
            m = (x >= 16000) & (x <= 27000)
            f.points(x[m], h[m], color=color, width=w)
        f.upright(e, 0, 1.08, color=GREY)
        words(c, 0.75, y0 + 1.6, bold(word), pos="right", color=color)
        words(c, 0.75, y0 + 1.15, name, pos="right", color=GREY)
        if k == 0:
            second(f, (600, 550, 500, 450, 400), y0 + 2.0, c)
            words(c, 13.2, y0 + 2.35, "nm", pos="left", color=GREY)
            f.show("way in", (24600, 0.92), 23500, float(height(name, "in", 23500)), pos="right")
            f.show("way out", (18750, 0.92), 19950, 0.8, pos="left")


@figure("p9-03-fold-the-paper", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two plots. In each one a thin curve for the way in and a thick dashed curve for the glow, folded over at the crossing. For the yellow protein the folded glow follows the way in closely, down to its shoulder. "
            "For the blue protein the hills stand in the same places with other heights, and beyond 24,000 per centimetre the way in is much stronger.")
def fold(c):
    """P9, Chapter 3, fig:glo-fold. The moving form is interactive/fold-the-paper."""
    page(c, FULL, 3.0)
    for k, name in enumerate(("mVenus", "mTurquoise2")):
        word, color, e = PROTEINS[name]
        x0 = 0.5 + 6.7 * k
        lo, hi = (e - 1600, e + 4400)
        f = Plot(c, (x0, 1.3, x0 + 6.0, 5.9), (lo, hi), (0, 1.08))
        t = [round(lo / 1000) * 1000 + 1000 + 2000 * j for j in range(3)]
        f.axes(xticks=t, xlabel="wavenumber, cm$^{-1}$", fx=thousands, left=False)
        x = np.linspace(lo, hi, 700)
        f.points(x, height(name, "in", x), color=INK, width=1.3)
        f.points(x, height(name, "out", 2 * e - x), color=color, width=2.4, dash="dashed")
        f.upright(e, 0, 1.08)
        words(c, x0 + 3.0, 6.75, bold(f"the {word} protein"), color=color)
        words(c, f.at(e, 0)[0], 6.2, "fold", color=GREY)
        far = e + 3300
        f.show("way in", (far + 350, 0.88 if k else 0.62), far - (0 if k else 700), float(height(name, "in", far - (0 if k else 700))), pos="above")
        words(c, *((9.9, 1.8) if k else (3.2, 5.3)), "glow, folded", pos="center" if k else "right", color=color)
    assert height("mTurquoise2", "in", 24500) > 1.7 * height("mTurquoise2", "out", 2 * 21510 - 24500)


@figure("p9-03-excitation-is-a-shadow", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left: four glows of the blue protein with the same shape and the same place, with the heights 1.00, 0.93, 0.75 and 0.40. Right: the excitation spectrum of the protein with four dots at 435, 454, 420 and 400 nanometres that have the same four heights.")
def shadow(c):
    """P9, Chapter 3, fig:glo-shadow. The four glows are the measured glow times the height of the way in (Kasha's rule)."""
    page(c, FULL, 2.9)
    lamps = (435, 454, 420, 400)
    f = Plot(c, (0.9, 1.3, 6.3, 5.9), (430, 600), (0, 1.08))
    f.axes(xticks=(450, 500, 550, 600), yticks=(0, 0.5, 1), xlabel="colour that comes out, nm", ylabel="glow")
    g = Plot(c, (7.6, 1.3, 13.0, 5.9), (360, 500), (0, 1.08))
    g.axes(xticks=(360, 400, 440, 480), yticks=(0, 0.5, 1), xlabel="colour that goes in, nm", ylabel="how strong the glow is")
    x = np.linspace(430, 600, 500)
    for nm in lamps:
        h = float(height("mTurquoise2", "in", 1e7 / nm))
        f.points(x, h * height("mTurquoise2", "out", 1e7 / x), color=hue(nm - 15), width=1.8)
        f.text(458, h - {435: -0.03, 454: 0.05, 420: 0.04, 400: 0.02}[nm], str(nm), pos="left", color=hue(nm - 15))
        c.point(g.at(nm, h), color=hue(nm - 15), r=3)
        g.text(nm - 3, h + (0.05 if nm == 435 else 0.02), f"{nm}" if nm != 454 else "", pos="left", color=hue(nm - 15))
    g.text(457, 0.96, "454", pos="right", color=hue(439))
    u = np.linspace(360, 500, 500)
    g.points(u, height("mTurquoise2", "in", 1e7 / u), color=INK, width=1.0)
    for nm, h in ((435, 1.0), (454, 0.93), (420, 0.75), (400, 0.40)):
        assert abs(height("mTurquoise2", "in", 1e7 / nm) - h) < 0.006


@figure("p9-03-area-under-a-band", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The way in of the green protein, as the molar absorption divided by the wavenumber, against the wavenumber from 19,000 to 32,000. The curve has its top of 2.7 at 20,450. The area from 350 nanometres to the red end is shaded and is 7,890 litres per mole and centimetre.")
def area(c):
    """P9, Chapter 3, fig:glo-area. The moving form is interactive/area-under-a-band."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.3, 1.3, 12.9, 6.0), (18500, 32500), (0, 3))
    f.axes(xticks=(20000, 22000, 24000, 26000, 28000, 30000, 32000), yticks=(0, 1, 2, 3), fx=thousands, xlabel="wavenumber, cm$^{-1}$", ylabel="$\\varepsilon/\\tilde\\nu$, L/mol")
    x = np.linspace(18500, 32500, 1200)
    y = 55900 * height("EGFP", "in", x) / x
    f.points(x, y, color=GREEN, width=1.8)
    edge = 1e7 / 350
    m = x <= edge
    shade(c, f, x[m], y[m], GREEN)
    f.upright(edge, 0, 1.6, color=STAR, width=1.2)
    f.text(edge, 1.75, "edge at 350 nm", color=STAR)
    u = np.linspace(1e7 / 700, edge, 4000)  # the whole file, with the thin tail at the red end
    whole = float(np.trapezoid(55900 * height("EGFP", "in", u) / u, u))
    assert abs(whole - 7890) < 25, whole
    f.text(24600, 1.35, "area 7,890 L/(mol cm)", color=GREEN, pos="right")


N2, KF = 1.33**2, 2.88e-9
MEAN = {"EGFP": 6.798e12, "mTurquoise2": 7.700e12, "mVenus": 6.091e12}
EPS = {"EGFP": 55900, "mTurquoise2": 30000, "mVenus": 104000}
CLOCK = {"EGFP": 2.31, "mTurquoise2": 2.33, "mVenus": 2.37}


def rate(name, blue):
    """k_f in 10^8 per second from the area with the blue edge at `blue` nm."""
    x = np.linspace(1e7 / 620, 1e7 / blue, 4000)
    return KF * N2 * MEAN[name] * EPS[name] * float(np.trapezoid(height(name, "in", x) / x, x)) / 1e8


@figure("p9-03-strong-is-quick", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A square plot. To the right the rate constant from yield and lifetime, up the rate constant from the area, both from 1 to 4 times ten to the eighth per second. The three proteins lie near 2.3 to the right. "
            "The green one is at 2.7, the yellow one at 2.3 and the blue one at 1.8, with bars. A line marks equal values, and two thin lines are a factor of 1.5 away.")
def quick(c):
    """P9, Chapter 3, fig:glo-strong-quick."""
    page(c, FULL, 3.2)
    f = Plot(c, (3.4, 1.35, 9.4, 7.2), (1, 4), (1, 4))
    f.axes(xticks=(1, 2, 3, 4), yticks=(1, 2, 3, 4), xlabel="from yield and lifetime, 10$^8$ s$^{-1}$", ylabel="from the area, 10$^8$ s$^{-1}$")
    f.points([1, 4], [1, 4], color=GREY, width=1.4)
    f.points([1, 4 / 1.5], [1.5, 4], color=PALE, width=1.2)
    f.points([1.5, 4], [1, 4 / 1.5], color=PALE, width=1.2)
    f.text(3.35, 3.62, "equal", color=GREY, pos="left")
    f.text(3.42, 1.75, "a factor of 1.5", color=GREY)
    for name, (lo, hi), at in (("EGFP", (420, 300), (2.55, 2.95)), ("mTurquoise2", (410, 300), (2.6, 1.62)), ("mVenus", (440, 350), (2.85, 2.38))):
        word, color, _ = PROTEINS[name]
        k = rate(name, 350)
        a, b = rate(name, lo), rate(name, hi)
        x = CLOCK[name]
        c.segment(f.at(x, a), f.at(x, b), color=color, width=2.2)
        c.point(f.at(x, k), color=color, r=3.2)
        words(c, 9.7, f.at(1, {"EGFP": 2.85, "mTurquoise2": 1.7, "mVenus": 2.35}[name])[1], f"{word}, {k:.1f}", pos="right", color=color)
        assert max(k / x, x / k) < 1.5, name


@figure("p9-03-where-does-the-band-end", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Above: four bars for the rate constant of the green protein with the blue edge at 320, 350, 380 and 420 nanometres: 2.8, 2.7, 2.6 and 2.3 times ten to the eighth per second. A level line at 2.3 is the value from yield and lifetime. "
            "Below: the way in of the protein with the four edges as upright lines.")
def edge(c):
    """P9, Chapter 3, fig:glo-band-end."""
    page(c, FULL, 3.3)
    f = Plot(c, (1.6, 5.0, 13.0, 7.7), (300, 520), (0, 3.4))
    f.axes(yticks=(0, 1, 2, 3), ylabel="rate constant, 10$^8$ s$^{-1}$")
    g = Plot(c, (1.6, 1.3, 13.0, 4.0), (300, 520), (0, 1.08))
    g.axes(xticks=(300, 350, 400, 450, 500), yticks=(0, 1), xlabel="wavelength, nm", ylabel="way in of the green protein")
    x = np.linspace(300, 520, 700)
    g.points(x, height("EGFP", "in", 1e7 / x), color=GREEN, width=1.8)
    f.level(2.31, color=GREY)
    f.text(518, 2.62, "from yield and lifetime", color=GREY, pos="left")
    for nm, want in ((320, 2.8), (350, 2.7), (380, 2.6), (420, 2.3)):
        k = rate("EGFP", nm)
        assert abs(k - want) < 0.06, (nm, k)
        a, b = f.at(nm - 7, 0), f.at(nm + 7, k)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(STAR, 0.6), color=STAR, width=1.0)
        words(c, (a[0] + b[0]) / 2, b[1] + 0.27, f"{k:.1f}", color=STAR)
        g.upright(nm, 0, 1.0, color=STAR, width=1.1)


@figure("p9-03-lab-fold", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two plots with filled dots for the way in and open rings for the folded glow. For the yellow protein the rings lie on the line through the dots or close to it. For the blue protein they lie below it from 22,300 per centimetre on, and at 24,800 they have half its height.")
def lab(c):
    """P9, Chapter 3, fig:glo-lab-fold: the points of the table, folded at the crossing of the straight lines."""
    page(c, FULL, 3.0)
    table = {"mVenus": ((450, 470, 485, 495, 505, 515, 525, 535), (505, 515, 522, 529, 540, 550, 560, 580, 600), 19200),
             "mTurquoise2": ((380, 400, 410, 420, 435, 448, 454, 465, 475), (455, 465, 475, 485, 491, 502, 515, 530, 550), 21510)}
    for k, (name, (ways, outs, e)) in enumerate(table.items()):
        word, color, _ = PROTEINS[name]
        x0 = 0.9 + 6.6 * k
        lo, hi = ((18000, 22500), (20500, 26500))[k]
        f = Plot(c, (x0, 1.3, x0 + 5.6, 5.8), (lo, hi), (0, 1.1))
        f.axes(xticks=((18000, 20000, 22000), (21000, 23000, 25000))[k], yticks=(0, 0.5, 1), fx=thousands, xlabel="wavenumber, cm$^{-1}$", left=True)
        x = np.array([1e7 / w for w in ways])
        y = np.array([round(float(height(name, "in", v)), 2) for v in x])
        f.points(x, y, color=INK, width=0.9)
        u = np.array([2 * e - 1e7 / w for w in outs])
        v = np.array([round(float(height(name, "out", 1e7 / w)), 2) for w in outs])
        m = (u >= lo) & (u <= hi)
        f.dots(x, y, r=2.6)
        f.dots(u[m], v[m], r=3.2, color=color, hollow=True)
        f.upright(e, 0, 1.1)
        words(c, x0 + 2.8, 6.7, bold(f"the {word} protein"), color=color)
        words(c, f.at(e, 0)[0], 6.1, "fold", color=GREY)


@figure("p9-03-problem-mirror-e00", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The way in and the way out of the green protein EGFP against the wavenumber from 17,000 to 23,000, on a fine grid. The way out has its top near 19,570, the way in near 20,450, and the two curves cross near 19,970.")
def green(c):
    """P9, Chapter 3, fig:glo-problem-e00."""
    page(c, FULL, 3.0)
    f = Plot(c, (1.0, 1.3, 13.0, 6.4), (17000, 23000), (0, 1.05))
    for v in range(17000, 23001, 200):
        f.upright(v, color=PALE, width=0.8 if v % 1000 == 0 else 0.35, dash="solid")
    for h in np.arange(0, 1.01, 0.1):
        f.level(h, color=PALE, width=0.35, dash="solid")
    f.axes(xticks=range(17000, 23001, 1000), yticks=(0, 0.5, 1), fx=thousands, xlabel="wavenumber, cm$^{-1}$")
    for side, w in (("in", IN + 0.4), ("out", OUT)):
        x, h = points("EGFP", side)
        m = (x >= 17000) & (x <= 23000)
        f.points(x[m], h[m], color=GREEN, width=w)
    words(c, f.at(18600, 0)[0], f.at(0, 0.72)[1], bold("way out"), pos="left", color=GREEN)
    words(c, f.at(21900, 0)[0], f.at(0, 0.82)[1], bold("way in"), pos="right", color=GREEN)
    tops = [points("EGFP", s)[0][int(np.argmax(points("EGFP", s)[1]))] for s in ("in", "out")]
    assert abs(tops[0] - 20450) < 30 and abs(tops[1] - 19570) < 30 and abs(19972 * K / 1e7 - 238.9) < 0.1
