"""P9, Chapter 1: the graphs. Energy of a mole of photons is K / wavelength with K = 119,627 kJ nm/mol. The sunlight is ASTM G173 (pvlib)."""

import csv
import os

from _p9_mea import (
    BAD,
    DONE,
    FULL,
    GREY,
    INK,
    STAR,
    K,
    Plot,
    card,
    figure,
    hue,
    math,
    np,
    page,
    tint,
    words,
)

COLOURS = "real"                         # light in its colours

R = 8.314462618e-3                       # kJ/(mol K)
BONDS = (("O-H", 463.5), ("C-H", 415.8), ("N-H", 390.9), ("C-C", 330.8), ("C-O", 327.4), ("Cl-Cl", 242.6))
SUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "E1", "sun-and-redness", "extract", "light.csv")


@figure("p9-01-price-list-of-bonds", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Six bars for the energy of a bond in kilojoules for each mole: O-H 464, C-H 416, N-H 391, C-C 331, C-O 327, Cl-Cl 243. At the end of each bar stands the longest wavelength that could pay: 258, 288, 306, 362, 365 and 493 nanometres.")
def prices(c):
    """P9, Chapter 1, fig:mea-price-list."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.6, 1.2, 9.9, 6.0), (0, 500), (0, 6))
    f.axes(xticks=(0, 100, 200, 300, 400, 500), xlabel="energy of the bond, kJ/mol")
    a, b = f.at(K / 700, 0)[0], f.at(K / 400, 0)[0]
    c.polygon([(a, 1.2), (b, 1.2), (b, 6.0), (a, 6.0)], fill="#FFF7DB", color=None)
    for k, (name, e) in enumerate(BONDS):
        y = 5.5 - k
        p, q = f.at(0, y - 0.3), f.at(e, y + 0.3)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(hue(K / e), 0.55), color=hue(K / e), width=1.1)
        words(c, 1.4, f.at(0, y)[1], name, pos="left")
        words(c, 11.9, f.at(0, y)[1], f"{K / e:.0f} nm", color=hue(K / e))
    words(c, 11.9, 6.45, "\\textbf{light up to}")
    words(c, (a + b) / 2, 6.45, "visible light", color="#7A5C00")


@figure("p9-01-colour-to-kilojoules", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A curve that falls from 479 kilojoules per mole at 250 nanometres to 160 at 750 nanometres. Three level lines mark bonds: O-H 464, C-C 331 and Cl-Cl 243. They meet the curve at 258, 362 and 493 nanometres.")
def slide(c):
    """P9, Chapter 1, fig:mea-colour-slide. The moving form is interactive/colour-to-kilojoules."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.5, 1.3, 11.2, 6.2), (250, 750), (100, 500))
    f.axes(xticks=(300, 400, 500, 600, 700), yticks=(100, 200, 300, 400, 500), xlabel="wavelength, nm", ylabel="energy of a mole of photons, kJ/mol")
    for w in range(400, 700, 10):
        x0, x1 = f.at(w, 0)[0], f.at(w + 10, 0)[0]
        c.polygon([(x0, 1.3), (x1, 1.3), (x1, 1.55), (x0, 1.55)], fill=hue(w + 5), color=None)
    for name, e in (("O-H", 463.5), ("C-C", 330.8), ("Cl-Cl", 242.6)):
        f.level(e, 250, 750, color=GREY, width=0.9)
        words(c, 11.35, f.at(0, e)[1], f"{name}, {e:.0f}", pos="right")
        c.point(f.at(K / e, e), color=STAR, r=2.4)
        words(c, f.at(K / e, 0)[0] + 0.15, f.at(0, e)[1] + 0.28, f"{K / e:.0f} nm", pos="right", color=STAR)
    f.curve(lambda w: K / w, color=INK, width=2.0)


@figure("p9-01-glass-lets-through", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Sunlight on the ground against the wavelength from 280 to 420 nanometres as a grey curve. Below it a blue curve for the light behind a window. It is nearly the same above 350 nanometres and nearly nothing below 310.")
def glass(c):
    """P9, Chapter 1, fig:mea-glass. The step of the glass goes through 0.9 above 350 nm and 0.1 at 300 nm. It is a sketch."""
    page(c, FULL, 2.7)
    with open(SUN, encoding="utf-8") as h:
        rows = [(float(r["wavelength_nm"]), float(r["ground_W_m2_nm"])) for r in csv.DictReader(h)]
    w, s = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
    pane = 0.92 / (1 + np.exp(-(w - 319.5) / 8.5))
    f = Plot(c, (1.5, 1.3, 12.9, 6.1), (280, 420), (0, 1.5))
    f.axes(xticks=(300, 320, 340, 360, 380, 400, 420), yticks=(0, 0.5, 1.0, 1.5), xlabel="wavelength, nm", ylabel="sunlight, W for each square metre and nanometre")
    a, b = f.at(360, 0)[0], f.at(385, 0)[0]
    c.polygon([(a, 1.3), (b, 1.3), (b, 6.1), (a, 6.1)], fill="#FBF0C9", color=None)
    f.points(w, s, color=GREY, width=1.5)
    f.points(w, s * pane, color=hue(450), width=1.8)
    f.text(372.5, 1.4, "turned Leary's", color="#7A5C00")
    f.text(372.5, 1.27, "paper yellow", color="#7A5C00")
    f.text(409, 1.36, "outside", color=GREY)
    f.text(404, 0.32, "behind the window", color=hue(450))
    f.text(404, 0.18, "(sketch)", color=hue(450))
    f.show("stopped", (298, 0.62), 312, 0.24, pos="above")


@figure("p9-01-check-which-colour-pays", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="An axis of wavelengths from 300 to 700 nanometres with four lamps at 365, 410, 450 and 620 nanometres. Beside it a card: a bond of 280 kilojoules for each mole.")
def which(c):
    """P9, Chapter 1, fig:mea-check-colour."""
    page(c, FULL, 2.3)
    f = Plot(c, (0.8, 1.6, 9.4, 4.6), (300, 700), (0, 1))
    f.axes(xticks=(300, 400, 500, 600, 700), xlabel="wavelength, nm", left=False)
    for nm, name in ((365, "P"), (410, "Q"), (450, "R"), (620, "S")):
        x = f.at(nm, 0)[0]
        c.segment((x, 1.6), (x, 3.9), color=hue(nm), width=4.0)
        words(c, x, 4.3, "\\textbf{" + name + "}", color=hue(nm))
        words(c, x, 4.9, str(nm), color=GREY)
    card(c, 10.0, 2.2, 13.2, 4.4, color=STAR, fill=tint(STAR, 0.88), width=1.3)
    words(c, 11.6, 3.7, "a bond costs")
    words(c, 11.6, 2.95, "\\textbf{280 kJ/mol}")


@figure("p9-01-share-against-temperature", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves of the share of the molecules with the energy of a photon against the temperature from 300 to 3000 kelvin, on a scale of powers of ten. For 700 nanometres it is ten to the minus 30 at 298 kelvin, for 450 nanometres ten to the minus 47. A flame of 1200 kelvin is marked, and a level line stands at one in a million.")
def share(c):
    """P9, Chapter 1, fig:mea-share: log10 of exp(-E/RT)."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.8, 1.3, 10.6, 6.2), (0, 3000), (-48, 0))
    f.axes(xticks=(0, 500, 1000, 1500, 2000, 2500, 3000), yticks=(-48, -36, -24, -12, 0), fy=lambda v: "1" if v == 0 else f"$10^{{{v:.0f}}}$", xlabel="temperature, K", ylabel="share of the molecules with the energy of a photon")
    for nm in (700, 450):
        f.curve(lambda t, e=K / nm: -e / (R * t) / math.log(10), 298.15, 3000, color=hue(nm), width=2.0)
        c.point(f.at(298.15, -K / nm / (R * 298.15) / math.log(10)), color=hue(nm), r=2.4)
    f.upright(1200, -48, 0, color=STAR, width=1.0)
    f.text(1240, -30, "a flame,", color=STAR, pos="right")
    f.text(1240, -33.5, "1200 K", color=STAR, pos="right")
    f.level(-6, 0, 3000, color=GREY, width=0.9)
    words(c, 10.75, f.at(0, -6)[1], "one in a million", pos="right", color=GREY)
    f.text(40, -20, "700 nm", color=hue(700), pos="right")
    f.text(380, -45.5, "450 nm", color=hue(450), pos="right")


@figure("p9-01-hot-for-a-moment", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A curve that jumps at time zero from 298 to 879 kelvin and falls back to 298 kelvin within about 50 picoseconds. A flat line below is the liquid at 298 kelvin.")
def moment(c):
    """P9, Chapter 1, fig:mea-hot: 298 + 581 exp(-t/10 ps), a model."""
    page(c, FULL, 2.4)
    f = Plot(c, (1.6, 1.3, 11.6, 5.2), (-5, 50), (200, 1000))
    f.axes(xticks=(0, 10, 20, 30, 40, 50), yticks=(200, 400, 600, 800, 1000), xlabel="time, ps", ylabel="temperature, K (model)")
    f.level(298.15, -5, 50, color=hue(480), width=1.6, dash="solid")
    f.points([-5, 0, 0], [298.15, 298.15, 879.5], color=STAR, width=2.0)
    f.curve(lambda t: 298.15 + 581.3 * np.exp(-t / 10), 0, 50, color=STAR, width=2.0)
    f.text(6, 780, "one molecule that took a photon", color=STAR, pos="right")
    f.text(24, 238, "the liquid around it", color=hue(480))


@figure("p9-01-a-million-from-one", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Four rows on a scale of powers of ten from one hundredth to ten million. A leaf: one eighth. One star for one photon: 1. A molecule that breaks in two: 2. Hydrogen with chlorine: up to one million.")
def million(c):
    """P9, Chapter 1, fig:mea-million."""
    page(c, FULL, 2.2)
    f = Plot(c, (5.2, 1.3, 12.9, 5.0), (-2, 7), (0, 4))
    f.axes(xticks=(-2, 0, 2, 4, 6), fx=lambda v: "1" if v == 0 else f"$10^{{{v:.0f}}}$", xlabel="molecules for each photon", left=False)
    f.upright(0, 0, 4, color=GREY)
    rows = (("a leaf: O$_2$, at most", 0.125, DONE), ("a star, by the second law", 1, STAR), ("a break into two pieces", 2, INK), ("hydrogen and chlorine: HCl, up to", 1e6, BAD))
    for k, (name, v, color) in enumerate(rows):
        y = 3.5 - k
        words(c, 5.0, f.at(0, y)[1], name, pos="left")
        f.points([0, math.log10(v)], [y, y], color=color, width=3.0)
        c.point(f.at(math.log10(v), y), color=color, r=2.8)


@figure("p9-01-lamp-and-clock", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Three straight falling lines on scales with powers of ten: hours for one mole of photons against the power of the light from 0.1 to 1000 watts, for 400, 550 and 700 nanometres. A dot marks 10 watts of 450 nanometres at 7.4 hours.")
def clock(c):
    """P9, Chapter 1, fig:mea-clock: t = K / (wavelength P)."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.7, 1.3, 9.9, 6.2), (-1, 3), (-1.5, 3))
    f.axes(xticks=(-1, 0, 1, 2, 3), yticks=(-1, 0, 1, 2, 3), fx=lambda v: "0.1" if v < 0 else str(10 ** int(v)), fy=lambda v: "0.1" if v < 0 else str(10 ** int(v)), xlabel="power of the light, W", ylabel="hours for one mole of photons")
    for nm in (400, 550, 700):
        f.curve(lambda p, w=nm: np.log10(K * 1000 / w / 3600) - p, -1, 3, color=hue(nm), width=1.8)
    f.level(math.log10(24), -1, 3, color=GREY, width=0.8)
    words(c, 10.05, f.at(0, math.log10(24))[1], "one day", pos="right", color=GREY)
    t = math.log10(K * 1000 / 450 / 10 / 3600)
    c.point(f.at(1, t), color=INK, r=2.8)
    f.show("10 W of blue: 7.4 h", (1.25, 1.95), 1.02, t + 0.06, pos="right")
    for k, nm in enumerate((400, 550, 700)):
        y = 3.6 - 0.55 * k
        c.segment((10.1, y), (10.8, y), color=hue(nm), width=2.0)
        words(c, 10.95, y, f"{nm} nm", pos="right", color=hue(nm))


def lamps(c, rows, top, step, height):
    """Lamps as bars: the place is the wavelength, the height is the power."""
    f = Plot(c, (1.5, 1.3, 12.7, height), (380, 720), (0, top))
    f.axes(xticks=(400, 450, 500, 550, 600, 650, 700), yticks=tuple(range(0, top + 1, step)), xlabel="wavelength, nm", ylabel="power of the light, W")
    for v in range(step, top + 1, step):
        f.level(v, 380, 720, color="#E5E7EB", width=0.6, dash="solid")
    for name, nm, p in rows:
        (x0, y0), (x1, y1) = f.at(nm - 5, 0), f.at(nm + 5, p)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(hue(nm), 0.35), color=hue(nm), width=1.2)
        words(c, (x0 + x1) / 2, y1 + 0.28, "\\textbf{" + name + f"}}, {nm} nm", color=hue(nm))


@figure("p9-01-check-red-or-blue-lamp", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three bars: a lamp of 420 nanometres with 8 watts, one of 600 nanometres with 7 watts and one of 690 nanometres with 4 watts.")
def red_or_blue(c):
    """P9, Chapter 1, fig:mea-check-lamps."""
    page(c, FULL, 2.5)
    lamps(c, (("X", 420, 8), ("Y", 600, 7), ("Z", 690, 4)), 9, 1, 5.5)


@figure("p9-01-problem-three-lamps", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three bars: a lamp of 405 nanometres with 8 watts, one of 530 nanometres with 6 watts and one of 660 nanometres with 5 watts.")
def three_lamps(c):
    """P9, Chapter 1, fig:mea-problem-lamps."""
    page(c, FULL, 2.5)
    lamps(c, (("1", 405, 8), ("2", 530, 6), ("3", 660, 5)), 9, 1, 5.5)
