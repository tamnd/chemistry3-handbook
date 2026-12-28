"""P9, Chapter 7: what the spectra decide. The curves of the two proteins are measured (data/P9/glowing-spectra), the others are invented."""

from _p9_07 import (
    EPS_TAKER, FILL, FULL, GIVER, GREY, INK, TAKER, YIELD_GIVER, Plot, arrow, bold, figure, np, overlap, page, reach, shade, spectrum, tint, words,
)

GLOW, BAND, OUT = spectrum("mTurquoise2", "out"), spectrum("mVenus", "in"), spectrum("mVenus", "out")


def line(f, curve, color, high=1.0, move=0, width=2.0, dash="solid", span=(400, 650)):
    x = [w for w in sorted(curve) if span[0] <= w + move <= span[1]]
    f.curve([w + move for w in x], [high * curve[w] for w in x], color, width, dash)
    return x


@figure("p9-07-three-signs", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left: the glow against the wavelength from 430 to 640 nanometres. A thin dashed curve is the giver by itself. A thick curve shows the pair: the first hill at 475 is half as high, and a second hill has appeared at 528. "
            "Right: two decays from 1. The giver by itself has the lifetime 4.0 nanoseconds, with the taker 2.0 nanoseconds.")
def signs(c):
    """P9, Chapter 7, fig:rul-three-signs. Areas count photons: 0.93 for the giver by itself, 0.465 and 0.32 for the pair with a share of one half."""
    page(c, 2.9)
    f = Plot(c, (0.6, 1.2, 7.5, 6.0), (430, 640), (0, 1.12))
    f.axes((450, 500, 550, 600), (), "wavelength, nm", "photons that come out")
    x = np.arange(441, 641)
    area_g, area_t = sum(GLOW.values()), sum(OUT.values())
    first = np.array([GLOW.get(int(w), 0.0) for w in x]) * 0.93 / area_g
    second = np.array([OUT.get(int(w), 0.0) for w in x]) * 0.64 / area_t
    top = first.max()
    assert abs(first.sum() - 0.93) < 0.02
    pair = 0.5 * first + 0.5 * second
    f.curve(x, first / top, GIVER, 1.2, "dashed")
    cut = 507
    left, right = x <= cut, x >= cut
    f.curve(x[left], pair[left] / top, GIVER, 2.2)
    f.curve(x[right], pair[right] / top, TAKER, 2.2)
    f.text(486, 0.98, "giver by itself", "right", dx=0.1, color=GIVER)
    f.text(530, 0.84, bold("1") + "  half as bright", "right", color=GIVER)
    arrow(c, f.at(474.5, 0.96), f.at(474.5, 0.54), GIVER)
    f.text(474.5, 0.64, bold("1"), "right", dx=0.1, color=GIVER)
    f.text(541, 0.55, bold("2") + "  the taker shines", "right", dx=0.0, color=TAKER)
    g = Plot(c, (8.9, 1.2, 13.1, 6.0), (0, 10), (0, 1.12))
    g.axes((0, 2, 4, 6, 8, 10), (0, 0.5, 1), "time, ns", "givers still excited")
    t = np.linspace(0, 10, 200)
    g.curve(t, np.exp(-t / 4), GIVER, 1.2, "dashed")
    g.curve(t, np.exp(-t / 2), GIVER, 2.2)
    g.text(4.4, 0.42, "4.0 ns", "right", color=GIVER)
    g.text(3.2, 0.75, bold("3") + "  twice as fast", "right", color=GIVER)
    g.text(2.6, 0.12, "2.0 ns", "left", color=GIVER)
    words(c, 13.1, 6.65, "model", "left", color=GREY)


@figure("p9-07-overlap-of-two-proteins", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The glow of mTurquoise2, a blue hill with its top at 474 nanometres and a shoulder at 500, and the band of mVenus, an ochre hill with its top at 515. The region under both curves, from about 460 to 540 nanometres, is shaded.")
def both(c):
    """P9, Chapter 7, fig:rul-overlap."""
    page(c, 2.9)
    f = Plot(c, (0.6, 1.2, 13.0, 6.0), (400, 640), (0, 1.1))
    f.axes((400, 450, 500, 550, 600), (), "wavelength, nm", "each with its top set to one")
    x = list(range(441, 580))
    shade(c, f, x, [min(GLOW.get(w, 0), BAND.get(w, 0)) for w in x], INK, 0.75)
    line(f, GLOW, GIVER, width=2.4, span=(400, 640))
    line(f, BAND, TAKER, width=1.4, span=(400, 640))
    tops = max(GLOW, key=GLOW.get), max(BAND, key=BAND.get)
    assert abs(tops[0] - 474) <= 1 and abs(tops[1] - 515) <= 1, tops
    f.text(462, 0.9, bold("glow"), "left", dx=-0.1, dy=0.2, color=GIVER)
    f.text(462, 0.9, "of the giver", "left", dx=-0.1, dy=-0.25, color=GIVER)
    f.text(526, 0.9, bold("band"), "right", dx=0.1, dy=0.2, color=TAKER)
    f.text(526, 0.9, "of the taker", "right", dx=0.1, dy=-0.25, color=TAKER)
    f.text(502, 0.22, "both")


@figure("p9-07-slide-the-taker", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="The Förster distance against the shift of the band, from 60 nanometres to the blue to 120 to the red. Dots for each step of 10 nanometres rise from 4.4 at the left to their top of 5.9 at 10 to the blue, have 5.85 at no shift, and fall to 4.4 at 100 and 4.1 at 120.")
def slide(c):
    """P9, Chapter 7, fig:rul-slide. The moving form is interactive/slide-the-taker."""
    page(c, 3.4)
    f = Plot(c, (1.3, 1.2, 13.0, 7.2), (-65, 125), (0, 7))
    f.axes((-60, -40, -20, 0, 20, 40, 60, 80, 100, 120), (0, 2, 4, 6), "the band is moved by, nm", "Förster distance $R_0$, nm", fx=lambda v: f"$-${-v}" if v < 0 else f"{v}")
    dots = [(s, reach(overlap(GLOW, BAND, EPS_TAKER, s), YIELD_GIVER)) for s in range(-60, 121, 10)]
    f.curve(*zip(*dots, strict=True), color=tint(GIVER, 0.4), width=1.2)
    for s, r in dots:
        f.mark(s, r, GIVER if s else TAKER, r=0.08, full=False)
    d = dict(dots)
    assert abs(d[0] - 5.85) < 0.005 and max(d, key=d.get) == -10 and [round(d[k], 1) for k in (-60, -10, 100, 120)] == [4.4, 5.9, 4.4, 4.1]
    f.text(0, d[0], bold("not moved: 5.85 nm"), "right", dx=0.05, dy=0.45, color=TAKER)


@figure("p9-07-check-better-pair", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Invented curves against the wavelength from 380 to 660 nanometres. The glow of the giver is a shaded hill at 500. Taker C has a band at 405, which ends before the glow begins. Taker A has a band of the same height at 510, right under the glow. Taker B has a band twice as high at 585, which meets only the red edge of the glow.")
def pair(c):
    """P9, Chapter 7, fig:rul-check-pair."""
    page(c, 2.9)
    f = Plot(c, (1.6, 1.2, 13.0, 6.0), (380, 660), (0, 2.2e5))
    f.axes((400, 450, 500, 550, 600, 650), (0, 1e5, 2e5), "wavelength, nm", "coefficient of the taker, L/(mol cm)", fy=lambda v: f"{v:,.0f}")
    x = np.arange(380, 661)
    hill = lambda m, s, h: h * np.exp(-((x - m) ** 2) / (2 * s * s))
    glow = hill(500, 16, 1.0)
    bands = {"C": (hill(405, 10, 1e5), INK), "A": (hill(510, 16, 1e5), TAKER), "B": (hill(585, 20, 2e5), "#9D174D")}
    shade(c, f, x, 1.5e5 * glow, GIVER, 0.8)
    f.curve(x, 1.5e5 * glow, GIVER, 1.0)
    j = {k: float((glow * b * x**4.0).sum() / glow.sum()) for k, (b, _) in bands.items()}
    assert j["A"] > 5 * j["B"] and reach(j["C"], 0.5) < 0.8, {k: reach(v, 0.5) for k, v in j.items()}
    for k, (b, color) in bands.items():
        f.curve(x, b, color, 2.0)
    f.text(405, 1.0e5, bold("taker C"), dy=0.3, color=INK)
    f.text(524, 0.9e5, bold("taker A"), "right", dy=0.0, color=TAKER)
    f.text(585, 2.0e5, bold("taker B"), dy=0.3, color="#9D174D")
    f.text(500, 1.5e5, bold("glow of the giver"), dy=0.3, color=GIVER)


@figure("p9-07-problem-two-curves", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two rows of five columns at 500, 520, 540, 560 and 580 nanometres. The glow of the giver is 0.2, 1.0, 0.7, 0.3 and 0.1. The coefficient of the taker in units of ten thousand is 1.0, 3.0, 8.0, 4.0 and 0.")
def columns(c):
    """P9, Chapter 7, fig:rul-problem-curves."""
    page(c, 3.0)
    waves = (500, 520, 540, 560, 580)
    glow, eps = (0.2, 1.0, 0.7, 0.3, 0.1), (1.0, 3.0, 8.0, 4.0, 0.0)
    j = sum(g * e * 1e4 * w**4 for g, e, w in zip(glow, eps, waves, strict=True)) / sum(glow)
    assert abs(j / 3.59e15 - 1) < 0.003 and abs(reach(j, 0.5) - 5.69) < 0.02
    for x0, vals, top, color, name, form in ((0.7, glow, 1.0, GIVER, "glow of the giver, $F_\\lambda$", "{:.1f}"), (7.4, eps, 8.0, TAKER, "$\\epsilon$ of the taker, $10^4$ L/(mol cm)", "{:.1f}")):
        words(c, x0 + 2.8, 6.95, name, color=color)
        c.segment((x0, 1.35), (x0 + 5.6, 1.35), color=INK, width=0.9)
        for k, (w, v) in enumerate(zip(waves, vals, strict=True)):
            u, h = x0 + 0.1 + 1.1 * k, 1.35 + 4.6 * v / top
            if v:
                c.polygon([(u, 1.35), (u + 0.98, 1.35), (u + 0.98, h), (u, h)], fill=tint(color, 0.55), color=color, width=0.9, layer=FILL)
            words(c, u + 0.49, h + 0.27, form.format(v) if v else "0")
            words(c, u + 0.49, 0.98, str(w))
        words(c, x0 + 2.8, 0.4, "wavelength, nm")
