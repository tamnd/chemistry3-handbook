"""Figures of P9 Chapter 13, Section 6 and its problems: the price of water, the field, two shares, headlines, streams of fates, dose and spot."""

from _p9_lgt import (
    CAT,
    DONE,
    FARADAY,
    FILL,
    FINE,
    FULL,
    GLOW,
    GREY,
    INK,
    ION,
    STAR,
    TAKER,
    VIOLET,
    WATER,
    Plot,
    bold,
    ceiling,
    figure,
    hue,
    np,
    page,
    stream,
    sun,
    tint,
    words,
)

HC = 1239.842                            # eV nm


@figure("p9-13-water-asks-for-1-23-volts", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="A scale of energy from 0 to 4 electronvolts. A line across at 1.23 for the price of water. A shaded band from 1.6 to 2.4 for what is needed in practice. Three arrows from zero: an infrared photon of 1100 nanometres with 1.13 ends below the line, a green photon of 530 nanometres with 2.34 ends in the band, and an ultraviolet photon of 360 nanometres with 3.44 ends above a dashed line at 3.25, the gap of strontium titanate.")
def asks(c):
    """P9, Chapter 13, fig:lgt-water-asks."""
    page(c, FULL, 2.75)
    price = WATER / 2 / FARADAY
    assert round(price, 2) == 1.23
    f = Plot(c, (1.4, 0.5, 13.2, 6.5), (0, 10), (0, 3.9))
    f.axes(yticks=(0, 1, 2, 3), ylabel="energy of one photon, eV")
    c.polygon([f.at(0, 1.6), f.at(10, 1.6), f.at(10, 2.4), f.at(0, 2.4)], fill=tint(DONE, 0.85), color=None, layer=FILL)
    c.segment(f.at(0, price), f.at(10, price), color=DONE, width=2.0)
    c.segment(f.at(0, 3.25), f.at(10, 3.25), color=ION, width=1.4, dash="dashed")
    words(c, *f.at(9.9, price - 0.17), "1.23 eV, the price", pos="left", color=DONE)
    words(c, *f.at(9.9, 2.0), "1.6 to 2.4 eV, in practice", pos="left", color=DONE)
    words(c, *f.at(9.9, 3.08), "3.25 eV, the gap of SrTiO$_3$", pos="left", color=ION)
    for x, nm, color, s in ((0.9, 1100, "#7F1D1D", "infrared"), (2.6, 530, hue(530), "green"), (4.3, 360, VIOLET, "ultraviolet")):
        e = HC / nm
        c.arrow(f.at(x, 0), f.at(x, e), color=color, width=2.6)
        words(c, *f.at(x + 0.12, 0.42), s, pos="right", color=color)
        words(c, *f.at(x + 0.12, 0.16), f"{nm:,} nm", pos="right", color=color, size=FINE)
    assert HC / 1100 < price < HC / 530 < 3.25 < HC / 360


@figure("p9-13-field-of-panels", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="The sun above a field of flat panels, four by five. A broad yellow stream with 100 kilowatts falls on the field. A thin line leaves it at the right to a small bottle: 760 watts, 23 grams of hydrogen in one hour. A broad stream leaves below: the rest warms the panels or goes away.")
def field(c):
    """P9, Chapter 13, fig:lgt-field."""
    page(c, FULL, 2.6)
    kept = 0.0076 * 1000 * 100
    grams = kept * 3600 / (WATER * 1000) * 2.016
    assert round(kept) == 760
    assert round(grams) == 23
    sun(c, 1.3, 5.6, 0.5)
    c.polygon([(1.9, 5.7), (1.6, 5.1), (3.2, 3.55), (6.7, 3.55)], fill=tint("#EAB308", 0.6), color=None, layer=FILL)
    words(c, 4.7, 5.4, "100 kW of sunlight", pos="right", color=STAR)
    far, near = ((3.0, 3.6), (7.8, 3.6)), ((1.0, 1.5), (7.2, 1.5))
    at = lambda u, v: tuple((1 - v) * ((1 - u) * np.array(near[0]) + u * np.array(near[1])) + v * ((1 - u) * np.array(far[0]) + u * np.array(far[1])))
    for i in range(5):
        for j in range(4):
            a, b, p, q = i / 5 + 0.012, (i + 1) / 5 - 0.012, j / 4 + 0.03, (j + 1) / 4 - 0.03
            c.polygon([at(a, p), at(b, p), at(b, q), at(a, q)], fill=tint(ION, 0.75), color=ION, width=0.8)
    words(c, 4.1, 0.95, "100 m$^2$ of panels")
    c.arrow((7.7, 2.6), (9.7, 2.6), color=DONE, width=1.4)
    words(c, 8.65, 2.95, "760 W", color=DONE)
    c.rounded_rect(9.9, 1.7, 10.7, 3.3, 0.2, color=DONE, fill=tint(DONE, 0.85), width=1.2)
    c.polygon([(10.15, 3.3), (10.45, 3.3), (10.45, 3.6), (10.15, 3.6)], fill="white", color=DONE, width=1.2, layer=FILL)
    words(c, 10.3, 2.5, "H$_2$", color=DONE)
    words(c, 10.95, 2.75, "23 g", pos="right", color=DONE)
    words(c, 10.95, 2.25, "in one hour", pos="right", color=DONE)
    words(c, 7.6, 0.35, "the other 99.24 kW: heat, and light that is not used", color=GREY)


@figure("p9-13-two-shares-side-by-side", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A graph with the longest wavelength that the powder takes, from 350 to 800 nanometres, and a share in percent from 0 to 100. A dashed level line at 100: every photon taken works. A solid curve rises from nearly 0 at 350 to 1.1 at 380, 7.9 at 500, 16 at 600 and 33 at 800. A filled dot at 380 nanometres and 0.76 percent for the field.")
def shares(c):
    """P9, Chapter 13, fig:lgt-two-shares, the still picture. The curve: half the photons up to the wavelength times 237.13 kJ/mol, of 1000 W on a square metre."""
    page(c, FULL, 2.85)
    nm, pc = ceiling()
    want = {380: 1.13, 500: 7.93, 600: 16.16, 800: 33.5}
    f = Plot(c, (1.6, 1.1, 13.0, 6.5), (340, 810), (0, 108))
    f.axes(xticks=(400, 500, 600, 700, 800), yticks=(0, 20, 40, 60, 80, 100), xlabel="longest wavelength that the powder takes, nm", ylabel="share, percent")
    on = nm >= 350
    c.segment(f.at(350, 100), f.at(800, 100), color=GLOW, width=1.8, dash="dashed")
    f.points(nm[on & (nm <= 800)], pc[on & (nm <= 800)], color=INK, width=2.0)
    for x, y in want.items():
        v = float(pc[list(nm).index(x)])
        assert abs(v - y) < 0.05, (x, v)
        c.point(f.at(x, v), color=INK, r=2.0, hollow=True)
        f.text(x - 4, v + 6, f"{v:.1f}")
    words(c, *f.at(575, 92), "of the photons that it takes: all work", color=GLOW)
    words(c, *f.at(630, 51), "of the energy of sunlight: at best this much is in the hydrogen", pos="center")
    c.point(f.at(380, 0.76), color=DONE, r=2.8)
    words(c, *f.at(392, 24), "the field:", pos="center", color=DONE)
    words(c, *f.at(392, 17), "0.76", pos="center", color=DONE)


@figure("p9-13-check-which-number", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four cards like cuts from a newspaper. 1: 90 percent of all photons did their work. 2: Ten times better than before! 3: 0.8 percent of the energy of sunlight on a field is now hydrogen. 4: 120 percent of the light energy is in the gas.")
def headlines(c):
    """P9, Chapter 13, fig:lgt-check-number. Invented headlines."""
    page(c, FULL, 2.35)
    text = (("90 percent of all photons", "did their work"), ("Ten times better", "than before!"), ("0.8 percent of the energy of", "sunlight on a field is in the gas"), ("120 percent of the light", "energy is in the gas"))
    for k, t in enumerate(text):
        x, y = 0.1 + 6.75 * (k % 2), 3.15 - 2.95 * (k // 2)
        c.polygon([(x, y), (x + 6.5, y + 0.06), (x + 6.45, y + 2.65), (x + 0.05, y + 2.6)], fill="#FAF7EF", color=GREY, width=0.9, layer=FILL)
        words(c, x + 0.45, y + 2.15, bold(str(k + 1)), color=STAR)
        c.segment((x + 0.9, y + 2.15), (x + 6.1, y + 2.15), color=GREY, width=0.6)
        for j, s in enumerate(t):
            words(c, x + 3.25, y + 1.45 - 0.6 * j, bold(s))


@figure("p9-13-problem-fates-streams", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A stream of 100 excited ions enters from the left and splits into three streams. The widest one, 89, goes to the partner A. A thin one, 7, falls back by itself. The thinnest one, 4, goes to oxygen.")
def fates(c):
    """P9, Chapter 13, fig:lgt-problem-fates. Widths true to the numbers of the solution."""
    page(c, FULL, 2.4)
    s = 3.4 / 100
    parts = ((7, GREY, "7 fall back by themselves", 5.3), (89, TAKER, "89 give an electron to A", 3.05), (4, CAT, "4 meet oxygen", 0.75))
    assert sum(p[0] for p in parts) == 100
    c.polygon([(0.3, 3.05 - 50 * s), (3.4, 3.05 - 50 * s), (3.4, 3.05 + 50 * s), (0.3, 3.05 + 50 * s)], fill=tint(STAR, 0.55), color=None, layer=FILL)
    words(c, 1.85, 3.3, "100")
    words(c, 1.85, 2.8, "excited ions")
    y = 3.05 + 50 * s
    for n, color, text, end in parts:
        y -= n * s / 2
        stream(c, 3.4, y, 7.6, end, n * s, color, k=0.55)
        y -= n * s / 2
        words(c, 8.25, end, text, pos="right", color=color)


@figure("p9-13-problem-dose-and-spot", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A graph with powers of ten on both axes: the edge of a spot from 2 to 20 nanometres, and the dose from 0.1 to 200 millijoules for each square centimetre. Two parallel falling lines. The one for 13.5 nanometres goes from 147 at an edge of 2 to 1.5 at 20. The one for 193 nanometres goes from 10 to 0.10.")
def dose(c):
    """P9, Chapter 13, fig:lgt-problem-dose. 400 photons on the spot, for a scatter of one in twenty."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.9, 1.1, 10.2, 6.4), (np.log10(1.8), np.log10(22)), (-1.1, 2.35))
    f.axes(xticks=[np.log10(v) for v in (2, 5, 10, 20)], yticks=(-1, 0, 1, 2), xlabel="edge of the spot, nm", ylabel="dose, mJ/cm$^2$", fx=lambda v: f"{10 ** v:.0f}", fy=lambda v: f"{10 ** v:g}")
    edge = np.array([2.0, 5, 10, 20])
    for nm, color, want in ((13.5, INK, (147, 23.5, 5.9, 1.5)), (193, VIOLET, (10.3, 1.65, 0.41, 0.10))):
        d = 400 * (6.62607015e-34 * 2.99792458e8 / (nm * 1e-9)) / (edge * 1e-7) ** 2 * 1000
        assert np.allclose(d, want, rtol=0.03), d
        f.points(np.log10(edge), np.log10(d), color=color, width=1.8)
        for x, y in zip(edge, d, strict=True):
            c.point(f.at(np.log10(x), np.log10(y)), color=color, r=2.2, hollow=True)
        words(c, 10.4, f.at(0, np.log10(d[-1]))[1], f"{nm:g} nm", pos="right", color=color)
    words(c, 10.4, 5.9, "400 photons", pos="right", color=GREY)
    words(c, 10.4, 5.4, "on each spot", pos="right", color=GREY)


