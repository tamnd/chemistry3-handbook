"""P9, Chapter 10: the graphs. Photons against bonds, what is left over, four photons for four bonds, pairs that get out, the dark after a flash, lines that bend."""

from _p9_10 import BACK, FULL, GREY, INK, LIGHT, PRICE, REACT, UNKNOWN, WRONG, Plot, bold, figure, lines, np, page, photon, ray, rows, tint, words

YIELD = {float(r["wavelength_nm"]): 0.37 * float(r["yield_against_248"]) for r in rows("acetone-helium", "lines.csv")}


@figure("p9-10-photons-against-bonds", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="One upright axis of energy from 200 to 440 kilojoules per mole. On the left photons: 280 nanometres 427, 302 nanometres 396, 340 nanometres 352, 400 nanometres 299, 493 nanometres 243. "
            "On the right bonds: C-H mean 416, the C-C bond of acetone 352, C-C mean 331, Cl-Cl 243.")
def against(c):
    """fig:ktn-photons-bonds."""
    page(c, 3.0)
    axis, low = 6.7, 0.45

    def y(e):
        return low + (e - 200) * 6.15 / 240
    c.segment((axis, low), (axis, 6.75), color=INK, width=1.4)
    for e in range(200, 441, 50):
        c.segment((axis - 0.08, y(e)), (axis + 0.08, y(e)), color=INK, width=0.8)
        words(c, axis + 0.55, y(e), str(e), color=GREY)
    words(c, axis, 7.15, "energy in kJ/mol", color=GREY)
    words(c, 2.9, 7.15, bold("one mole of photons"), color=LIGHT)
    words(c, 10.7, 7.15, bold("one mole of bonds"), color=REACT)
    for nm, name in ((280, ""), (302, ""), (340, ""), (400, ", violet"), (493, ", blue-green")):
        e = photon(nm)
        ray(c, (4.1, y(e)), (axis - 0.12, y(e)))
        words(c, 3.95, y(e), f"{nm} nm{name}: {e:.0f}", "left")
    for e, name in ((415.8, "C-H, a mean: 416"), (PRICE, "C-C beside C=O in acetone: 352"), (330.8, "C-C, a mean: 331"), (242.6, "Cl-Cl: 243")):
        own = e == PRICE
        c.segment((axis + 1.0, y(e)), (axis + 1.7, y(e)), color=REACT, width=3.2 if own else 2.0)
        words(c, axis + 1.85, y(e), name, "right", color=REACT if own else INK)
    assert round(photon(340)) == PRICE and round(photon(493)) == 243


@figure("p9-10-enough-is-not-always", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Four columns for 280, 302, 320 and 327.5 nanometres. Above, the energy left over: 75, 44, 22 and 13 kilojoules per mole. Below, the yield of acetyl radicals: no value at 280, then 1.07, 0.11 and 0.05.")
def enough(c):
    """fig:ktn-enough."""
    page(c, 3.4)
    xs = (3.9, 6.5, 9.1, 11.7)
    lines(c, 0.1, 7.3, [bold("left over"), "in kJ/mol"], pos="right", color=LIGHT)
    lines(c, 0.1, 3.0, [bold("yield"), "acetyl radicals", "for one photon"], pos="right", color=REACT)
    left = [photon(nm) - PRICE for nm in (280, 302, 320, 327.5)]
    assert [round(v) for v in left] == [75, 44, 22, 13]
    for x, v in zip(xs, left, strict=True):
        h = v * 2.7 / 80
        c.polygon([(x - 0.55, 4.85), (x + 0.55, 4.85), (x + 0.55, 4.85 + h), (x - 0.55, 4.85 + h)], fill=tint(LIGHT, 0.5), color=LIGHT, width=0.9)
        words(c, x, 4.85 + h + 0.27, f"{v:.0f}")
    c.segment((2.8, 4.85), (12.9, 4.85), color=INK, width=1.0)
    for x, nm in zip(xs, ("280", "302", "320", "327.5"), strict=True):
        words(c, x, 4.45, f"{nm} nm", color=GREY)
    for x, nm in zip(xs[1:], (302.0, 320.0, 327.5), strict=True):
        v = YIELD[nm]
        h = v * 2.9 / 1.1
        c.polygon([(x - 0.55, 0.45), (x + 0.55, 0.45), (x + 0.55, 0.45 + h), (x - 0.55, 0.45 + h)], fill=tint(REACT, 0.5), color=REACT, width=0.9)
        words(c, x, 0.45 + h + 0.27, f"{v:.2f}")
    assert [round(YIELD[k], 2) for k in (302.0, 320.0, 327.5)] == [1.07, 0.11, 0.05]
    lines(c, xs[0], 1.35, ["no point in", "the archive"], color=GREY)
    c.segment((2.8, 0.45), (12.9, 0.45), color=INK, width=1.0)


@figure("p9-10-check-has-it-enough", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Four pairs of columns. A: photon 399, bond 350. B: photon 342, bond 330. C: photon 299, bond 305. D: photon 239, bond 360.")
def check(c):
    """fig:ktn-check-enough."""
    page(c, 2.55)
    for k, (name, nm, price) in enumerate((("A", 300, 350), ("B", 350, 330), ("C", 400, 305), ("D", 500, 360))):
        x, e = 1.95 + 3.2 * k, photon(nm)
        for dx, v, color, below in ((-0.62, e, LIGHT, f"{nm} nm"), (0.62, price, INK, "bond")):
            h = v * 4.4 / 400
            c.polygon([(x + dx - 0.48, 0.95), (x + dx + 0.48, 0.95), (x + dx + 0.48, 0.95 + h), (x + dx - 0.48, 0.95 + h)], fill=tint(color, 0.55 if color == LIGHT else 0.75), color=color, width=0.9)
            words(c, x + dx, 0.95 + h + 0.27, f"{v:.0f}")
            words(c, x + dx, 0.6, below, color=color)
        words(c, x, 6.1, bold(name))
    c.segment((0.4, 0.95), (13.1, 0.95), color=INK, width=1.0)
    words(c, 6.7, 0.12, "all energies in kJ/mol", color=GREY)
    assert [round(photon(v)) for v in (300, 350, 400, 500)] == [399, 342, 299, 239]


@figure("p9-10-gas-liquid-solid", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A scale from 0 to 100 pairs that get away. Thin gas: nearly all, drawn as a sketch. Common liquids: a bar from 30 to 80. Solid plastic: a bar from 1 to 10.")
def crowd(c):
    """fig:ktn-gas-liquid-solid."""
    page(c, 2.2)
    f = Plot(c, (3.0, 1.25, 12.9, 5.0), (0, 100), (0, 3))
    f.axes(range(0, 101, 20), (), xlabel="of 100 pairs, so many get away from each other", lines=False)
    for y, name, a, b, color in ((2.5, "thin gas", 93, 100, GREY), (1.5, "common liquids", 30, 80, UNKNOWN), (0.5, "solid plastic", 1, 10, REACT)):
        p, q = f.at(a, y - 0.27), f.at(b, y + 0.27)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="white" if color == GREY else tint(color, 0.5), color=color, width=1.2, dash="dashed" if color == GREY else "solid")
        words(c, 2.85, f.at(0, y)[1], name, "left")
        if color == GREY:
            f.text(90, y, "a sketch: no wall", "left", color=GREY)
        else:
            f.text(b, y, f"{a} to {b}", "right", dx=0.15)


def left(t):
    """The share of the radicals of the flash that is left after t seconds: 2 k n0 = 2 in a second."""
    return 1 / (1 + 2 * 1.0e9 * 1.0e-9 * np.asarray(t, float))


def made(t):
    """The product that each radical of the flash has made: the integral of 1000 left(t)."""
    return 500 * np.log(1 + 2 * np.asarray(t, float))


@figure("p9-10-dark-after-the-flash", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two curves of a model over ten seconds of darkness. Above, the share of radicals falls from 100 percent to 50 at half a second and to 5 at ten seconds. Below, the product for each radical grows to 1522 molecules and is still growing.")
def dark(c):
    """fig:ktn-dark."""
    page(c, 3.4)
    t = np.linspace(0, 10, 300)
    c.polygon([(0.95, 0.95), (12.95, 0.95), (12.95, 8.15), (0.95, 8.15)], fill="#F1F2F4", color=None, layer=BACK)
    up = Plot(c, (1.6, 5.0, 12.9, 7.6), (0, 10), (0, 100))
    up.axes((), (0, 50, 100), ylabel="radicals that are left, in percent of the flash (model)")
    up.curve(t, 100 * left(t), WRONG, 2.0)
    up.mark(0.5, 50, WRONG, full=False)
    up.text(0.5, 50, "half after 0.5 s", "right", dx=0.2, dy=0.1)
    up.text(10, 100 * float(left(10)), "one of 21", "left", dy=0.3)
    low = Plot(c, (1.6, 0.95, 12.9, 3.9), (0, 10), (0, 1600))
    low.axes(range(0, 11, 2), (0, 500, 1000, 1500), xlabel="seconds of darkness after the flash", ylabel="molecules of product for each radical of the flash (model)")
    low.curve(t, made(t), REACT, 2.0)
    low.mark(10, float(made(10)), REACT, full=False)
    low.text(9.7, 1522, "1522 after ten seconds", "left", dy=-0.62)
    low.text(0.35, 60, "1 was made in the flash", "right", dx=0.35, dy=0.1, color=LIGHT)
    assert round(float(made(10))) == 1522 and abs(float(left(10)) - 1 / 21) < 1e-12
    grid = np.linspace(0, 10, 200_001)
    assert abs(float(np.trapezoid(1000 * left(grid), grid)) - float(made(10))) < 0.01


@figure("p9-10-problem-lines-that-bend", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Two graphs of one divided by the yield against helium. Left, 302 nanometres: the points rise from 0.36 to 1.05 almost on a line. Right, 325 nanometres: they rise steeply from 3 to 6 and then slowly to about 15.")
def bend(c):
    """fig:ktn-problem-bend."""
    page(c, 3.4)
    points = [r for r in rows("acetone-helium", "points.csv") if r["remark"] != "twice in the file"]
    for x0, nm, xs, ys, xt, yt in ((1.0, 302, (0, 9), (0, 1.2), range(0, 10, 2), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2)), (7.9, 325, (0, 3.6), (0, 21), range(4), range(0, 22, 3))):
        f = Plot(c, (x0, 1.35, x0 + 5.4, 7.3), xs, ys)
        f.axes(xt, yt)
        mine = [r for r in points if float(r["wavelength_nm"]) == nm]
        for r in mine:
            x, y, e = float(r["helium_per_cm3"]) / 1e18, float(r["value"]), float(r["error"])
            assert xs[0] <= x <= xs[1] and y + e <= ys[1], (nm, x, y)
            f.bar(x, y - e, y + e, UNKNOWN, 0.05)
            f.mark(x, y, UNKNOWN, 0.07)
        words(c, x0 + 0.25, 7.0, bold(f"{nm} nm"), "right")
    words(c, 0.4, 8.05, "one divided by the yield, compared with 248 nm", "right")
    words(c, 6.9, 0.35, "helium, in $10^{18}$ atoms in 1 cm³")


