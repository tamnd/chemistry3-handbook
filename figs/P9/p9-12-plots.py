"""P9, Chapter 12: the graphs. All curves come from the calculation of `_p9_chp` (bands of data/E2/ozone-light, Sun straight above, nothing thrown
aside). The curves of invented gases say so."""

from _p9_chp import DU, HEIGHTS, MID, OXY, OZO, OZONE, PHI, S2, S3, SUN, UP, UP2, A, B, Z, above, depth, floor, light, np, oxygen, shadow, star_yield, ten, uv
from _p9_mea import BAD, DONE, FILL, FULL, GREY, INK, PALE, STAR, Plot, card, figure, math, page, tint, words

COLOURS = "real"                         # dark blue to rose stands for ultraviolet light, which has no colour for the eye

GROUND = "#8A6A3B"
W = 13.46


def stairs(a, b, y):
    """The bands as steps: the points of a line that is level over each band."""
    return np.ravel(np.column_stack([a, b])), np.ravel(np.column_stack([y, y]))


def logs(y, low=1e-300):
    return np.log10(np.maximum(y, low))


@figure("p9-12-sun-above-and-below", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Photons for each nanometre against the wavelength from 175 to 420 nanometres, on a scale by powers of ten. The upper line, the top of the air, rises from ten to the 11 to more than ten to the 14. The lower line, the ground, lies on it above 330 nanometres and falls below ten to the 6 at 285.")
def sunlight(c):
    """P9, Chapter 12, fig:chp-sun-above-below."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.35, 1.25, 13.1, 6.55), (175, 420), (6, 15.4))
    f.axes(xticks=(200, 250, 300, 350, 400), yticks=(6, 8, 10, 12, 14), fy=ten, xlabel="wavelength, nm", ylabel="photons for each cm$^2$, second and nm")
    m = B < 425
    x, top = stairs(A[m], B[m], logs(SUN[m] / (B - A)[m]))
    low = stairs(A[m], B[m], logs((light(0) / (B - A))[m]))[1]
    x, top, low = x[x <= 420], top[x <= 420], low[x <= 420]
    k = low > 6
    c.polygon([f.at(u, v) for u, v in zip(x, top, strict=True)] + [f.at(u, max(v, 6)) for u, v in zip(x[::-1], low[::-1], strict=True)], fill=tint(OZO, 0.86), color=None, layer=FILL)
    f.points(x, top, color=STAR, width=1.8)
    f.points(x[k], low[k], color=GROUND, width=1.8)
    f.text(205, 13.5, "top of the air", color=STAR)
    f.text(299, 8.6, "at the ground", color=GROUND, pos="right")
    f.text(232, 9.3, "taken by oxygen")
    f.text(232, 8.45, "and ozone")
    f.text(366, 13.0, "one on the other")


@figure("p9-12-check-what-is-left", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three lines a, b and c for the photons for each nanometre from 280 to 340 nanometres, on a scale by powers of ten. Line a is the highest and nearly level. Line b falls to ten to the 10 at 280. Line c falls below ten to the 7 near 287. All three meet near 330.")
def stops(c):
    """P9, Chapter 12, fig:chp-check-left."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.35, 1.25, 12.4, 6.0), (280, 340), (7, 14.9))
    f.axes(xticks=(280, 290, 300, 310, 320, 330, 340), yticks=(8, 10, 12, 14), fy=ten, xlabel="wavelength, nm", ylabel="photons for each cm$^2$, second and nm")
    m = (MID > 270) & (MID < 350)
    for name, z, dash, u, dy in (("a", 74, "solid", 283, 0.5), ("b", 25, "dashed", 288, 0.75), ("c", 0, "solid", 293.5, 1.0)):
        y = logs((light(z) / (B - A))[m])
        x = np.linspace(280, 340, 241)
        v = np.interp(x, MID[m], y)
        k = v > 7
        f.points(x[k], v[k], color=INK, width=1.9, dash=dash)
        f.text(u, float(np.interp(u, x, v)) + dy, "\\textbf{" + name + "}")


COLOUR5 = ((250, 30), (280, 36.6), (300, 21), (310, 12), (330, 16))


def share_axes(c, frame, top=75):
    f = Plot(c, frame, (0, 1), (0, top))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=range(0, top + 1, 10), xlabel="share of the light that is left", ylabel="height, km")
    return f


@figure("p9-12-floor-by-floor", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="The height from 0 to 70 kilometres against the share of the light that is left, for five colours. The curves of 250, 280 and 300 nanometres cross the dashed line at 37 percent at 45, 41 and 27 kilometres. Those of 310 and 330 nanometres reach the ground with 0.40 and 0.94.")
def floors(c):
    """P9, Chapter 12, fig:chp-floor-by-floor. The moving form is interactive/floor-by-floor."""
    page(c, FULL, 3.4)
    f = share_axes(c, (1.0, 1.25, 10.9, 7.75), 70)
    f.upright(math.exp(-1))
    f.text(math.exp(-1), 73, "37 percent", color=GREY)
    for nm in (250, 280, 300, 310, 330):
        y = np.exp(-depth(nm))
        f.points(y[:141], HEIGHTS[:141], color=uv(nm), width=2.0)
        z = floor(nm)
        if z:
            c.point(f.at(math.exp(-1), z), color=uv(nm), r=2.6)
            f.text(math.exp(-1) + 0.02, z + 5.2 if nm == 250 else z - 1.9, f"{nm} nm, {z:.0f} km", color=uv(nm), pos="right")
        else:
            x = float(y[0])
            f.text(x + (0.02 if nm == 310 else -0.02), 2.6 if nm == 310 else 6.5, f"{nm} nm", color=uv(nm), pos="right" if nm == 310 else "left")
    for z in range(0, 70, 2):                                                # the ozone as a strip of grey beside the plot
        g = float(np.interp(z + 1, Z, OZONE, right=0)) / OZONE.max()
        (x0, y0), (x1, y1) = f.at(0, z), f.at(0, z + 2)
        c.polygon([(11.6, y0), (12.7, y0), (12.7, y1), (11.6, y1)], fill=tint(OZO, 1 - 0.75 * g), color=None, layer=FILL)
    c.polygon([(11.6, 1.25), (12.7, 1.25), (12.7, 7.75), (11.6, 7.75)], color=GREY, width=0.7)
    words(c, 12.15, 0.9, "ozone,")
    words(c, 12.15, 0.45, "dark: much")


@figure("p9-12-cross-section-of-ozone", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The shadow of a molecule in square centimetres against the wavelength from 175 to 340 nanometres, by powers of ten. The line of ozone dips to 3 times ten to the minus 19 near 200, rises to ten to the minus 17 at 255 and falls to 3 times ten to the minus 21 at 340. The line of oxygen falls from 5 times ten to the minus 24 at 175 to ten to the minus 24 at 240.")
def shadows(c):
    """P9, Chapter 12, fig:chp-cross-section."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.45, 1.25, 13.1, 6.55), (175, 345), (-24.6, -16.2))
    f.axes(xticks=(180, 200, 220, 240, 260, 280, 300, 320, 340), yticks=(-24, -22, -20, -18), fy=ten, xlabel="wavelength, nm", ylabel="shadow of one molecule, cm$^2$")
    m = MID < 350
    f.points(*stairs(A[m], np.minimum(B[m], 345), logs(S3[m])), color=OZO, width=1.8)
    k = S2 > 3e-25
    f.points(*stairs(A[k], B[k], logs(S2[k])), color=OXY, width=1.8)
    f.text(262, -16.6, "ozone", color=OZO, pos="right")
    f.text(192, -23.7, "oxygen", color=OXY, pos="right")
    f.upright(242)
    f.text(244, -22.2, "from here on a photon", pos="right")
    f.text(244, -22.95, "cannot break oxygen", pos="right")


@figure("p9-12-where-most-is-taken", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three curves against the height from 15 to 65 kilometres, each as a share of its largest value. The ozone falls from its top at 22 kilometres. The light of 280 nanometres rises from nothing at 30 to one at 60. Their product is a hill with its top at 41 kilometres.")
def two_hands(c):
    """P9, Chapter 12, fig:chp-most-taken."""
    page(c, FULL, 2.9)
    z = np.linspace(10, 65, 551)
    o = np.interp(z, Z, OZONE)
    left = np.exp(-shadow(280, S3) * np.array([above(h) for h in z]))
    p = o * left
    f = Plot(c, (1.2, 1.25, 13.1, 6.4), (10, 65), (0, 1.08))
    f.axes(xticks=(10, 20, 30, 40, 50, 60), yticks=(0, 0.5, 1), xlabel="height, km", ylabel="share of the largest value")
    c.polygon([f.at(10, 0)] + [f.at(u, v) for u, v in zip(z, p / p.max(), strict=True)] + [f.at(65, 0)], fill=tint(STAR, 0.8), color=None, layer=FILL)
    f.points(z, o / OZONE.max(), color=OZO, width=1.8)
    f.points(z, left, color=uv(280), width=1.8, dash="dashed")
    f.points(z, p / p.max(), color=STAR, width=2.2)
    f.text(15.4, 0.94, "ozone", color=OZO, pos="left")
    f.text(56, 0.86, "light of 280 nm", color=uv(280), pos="right")
    top = z[p.argmax()]
    f.text(top + 9.2, 0.45, "light that", color=STAR, pos="right")
    f.text(top + 9.2, 0.33, "is taken", color=STAR, pos="right")


@figure("p9-12-height-of-most-loss", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The floor of a colour in kilometres against the wavelength from 176 to 310 nanometres. The line goes down from 33 to a dip of 30 at 200, up to 45 at 250 and down to the ground at 309. A dashed line for ozone without oxygen lies lower near 200, with 26.")
def dip(c):
    """P9, Chapter 12, fig:chp-floors-by-colour."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.2, 1.25, 13.1, 6.4), (175, 340), (0, 50))
    f.axes(xticks=(180, 200, 220, 240, 260, 280, 300, 320, 340), yticks=(0, 10, 20, 30, 40, 50), xlabel="wavelength, nm", ylabel="floor, km")
    nm = np.arange(176.25, 310, 0.25)
    y = [(x, floor(x)) for x in nm]
    y = [(u, v) for u, v in y if v is not None]
    end = y[-1][0]
    z = np.linspace(10, 60, 1001)
    n = np.array([above(h) for h in z])
    single = [(x, float(np.interp(-1, -shadow(x, S3) * n, z))) for x in nm if x < 235]
    f.room(end, 340, color=GROUND, k=0.88)
    f.points([q[0] for q in single], [q[1] for q in single], color=OZO, width=1.6, dash="dashed")
    f.points([q[0] for q in y] + [end], [q[1] for q in y] + [0], color=INK, width=2.2)
    f.text(205, 18.5, "ozone by itself", color=OZO)
    f.text(182, 39, "both gases", pos="right")
    f.text(325, 27, "no floor:", color=GROUND)
    f.text(325, 22.6, "it reaches", color=GROUND)
    f.text(325, 18.2, "the ground", color=GROUND)
    f.text(200, 34, "30 km")
    f.text(252, 48.2, "250 nm, 45 km")
    for q in (200, 250):
        c.point(f.at(q, floor(q)), color=INK, r=2.4)


@figure("p9-12-check-low-sun", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The share of the light at the ground against the angle of the Sun from straight above, 0 to 80 degrees. The upper curve starts at 0.79 and falls to 0.26 at 80. The lower one starts at 0.16, is 0.04 at 55 and nearly zero from 75 on.")
def low_sun(c):
    """P9, Chapter 12, fig:chp-check-low."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.2, 1.25, 13.1, 5.7), (0, 85), (0, 0.85))
    f.axes(xticks=range(0, 81, 10), yticks=(0, 0.2, 0.4, 0.6, 0.8), xlabel="angle of the Sun from straight above, degrees", ylabel="share of the light at the ground")
    for v in (0.2, 0.4, 0.6, 0.8):
        f.level(v, color="#E5E7EB", width=0.6, dash="solid")
    column = above(0)
    for nm, dash in ((305, "solid"), (320, "dashed")):
        f.curve(lambda t, s=shadow(nm, S3): np.exp(-s * column / np.cos(np.radians(t))), 0, 85, color=INK, width=2.0, dash=dash)
    f.text(56, 0.745, "one colour")
    f.text(34, 0.255, "another colour")


FLUX0 = light(0) / (B - A)


@figure("p9-12-three-curves-one-rate", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Four panels one under another with the wavelength from 285 to 330 nanometres. The photons at the ground start near 295 and grow. The shadow of ozone falls. The yield is 0.95 up to 305, then falls to zero at 325. The product is a hill from 295 to 322 with its top near 305.")
def three_curves(c):
    """P9, Chapter 12, fig:chp-three-curves. The moving form is interactive/three-curves-one-rate."""
    page(c, FULL, 3.6)
    x = np.linspace(285, 330, 181)
    flux, sig = np.exp(np.interp(x, MID, np.log(np.maximum(FLUX0, 1e-99)))), np.array([shadow(u, S3) for u in x])
    phi = np.array([star_yield(u) for u in x])
    hill = flux * sig * phi
    rows = (("photons", flux / 1e14, 1.7, uv(300), "10$^{14}$ for each cm$^2$, s and nm", (0, 1)),
            ("shadow", sig / 1e-19, 24, OZO, "10$^{-19}$ cm$^2$", (0, 20)),
            ("yield", phi, 1.15, DONE, "", (0, 1)),
            ("product", hill / 1e-6, 3.6, STAR, "10$^{-6}$ s$^{-1}$ for each nm", (0, 3)))
    for k, (name, y, top, color, unit, ticks) in enumerate(rows):
        y0 = 1.25 + 1.95 * (3 - k)
        f = Plot(c, (3.1, y0, 13.1, y0 + 1.5), (285, 330), (0, top))
        f.axes(xticks=(290, 300, 310, 320, 330) if k == 3 else (), yticks=ticks, xlabel="wavelength, nm" if k == 3 else "")
        c.polygon([f.at(285, 0)] + [f.at(u, min(v, top)) for u, v in zip(x, y, strict=True)] + [f.at(330, 0)], fill=tint(color, 0.8), color=None, layer=FILL)
        f.points(x, y, color=color, width=2.0)
        words(c, 0.2, y0 + 0.85, "\\textbf{" + name + "}", pos="right", color=color)
        if k < 3:
            words(c, 0.75, y0 + 0.08, "times" if k < 2 else "gives", pos="right", color=GREY)
        if unit:
            words(c, 12.95 if k else 3.3, y0 + 1.5, unit, pos="left" if k else "right")


ROWS = ((289.9, 298.5, 0.06), (298.5, 303.0, 0.43), (303.0, 307.7, 1.29), (307.7, 312.5, 0.92), (312.5, 317.5, 0.47), (317.5, 322.5, 0.11))


@figure("p9-12-area-is-the-rate", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Six blocks side by side over the wavelength from 290 to 322.5 nanometres. Their areas are 0.06, 0.43, 1.29, 0.92, 0.47 and 0.11 in units of ten to the minus 5 per second. The third block, from 303 to 307.7, is the highest. The sum is 3.3.")
def area(c):
    """P9, Chapter 12, fig:chp-area."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.2, 1.25, 13.1, 5.9), (288, 325), (0, 0.32))
    f.axes(xticks=(290, 295, 300, 305, 310, 315, 320, 325), yticks=(0, 0.1, 0.2, 0.3), xlabel="wavelength, nm", ylabel="product, 10$^{-5}$ s$^{-1}$ for each nm")
    for a, b, j in ROWS:
        h = j / (b - a)
        strong = a in (303.0, 307.7)
        (x0, y0), (x1, y1) = f.at(a, 0), f.at(b, h)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(STAR, 0.45 if strong else 0.8), color=STAR, width=1.2)
        words(c, (x0 + x1) / 2, (y0 + y1) / 2 if h > 0.06 else y1 + 0.28, f"{j:.2f}")
    f.text(323.6, 0.27, "the numbers in the blocks", pos="left")
    f.text(323.6, 0.235, "are areas, and their sum", pos="left")
    f.text(323.6, 0.2, "is 3.3 $\\times$ 10$^{-5}$ s$^{-1}$", pos="left")


@figure("p9-12-rates-against-height", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Three rate constants by powers of ten against the height from 0 to 60 kilometres. Ozone breaking in any way goes from 4 times ten to the minus 4 at the ground to 8 times ten to the minus 3. Ozone giving an excited atom goes from 3 times ten to the minus 5 to 7 times ten to the minus 3. Oxygen breaking falls from 6 times ten to the minus 10 at 60 kilometres to below ten to the minus 15 at 10.")
def rates(c):
    """P9, Chapter 12, fig:chp-rates-height."""
    page(c, FULL, 3.1)
    f = Plot(c, (1.2, 1.25, 12.9, 6.95), (-16, -1), (0, 60))
    f.axes(xticks=range(-16, -1, 2), yticks=range(0, 61, 10), fx=ten, xlabel="rate constant $J$, s$^{-1}$", ylabel="height, km")
    z = np.arange(0, 60.1, 1.0)
    j = np.array([[(light(h) * s).sum() for s in (S2, S3, S3 * PHI)] for h in z])
    k = j[:, 0] > 1e-16
    f.points(logs(j[k, 0]), z[k], color=OXY, width=2.0)
    f.points(logs(j[:, 2]), z, color=STAR, width=2.0)
    f.points(logs(j[:, 1]), z, color=OZO, width=2.0)
    f.text(-11.7, 34, "O$_2$ breaks", color=OXY, pos="left")
    f.text(-3.15, 9, "O$_3$ breaks", color=OZO, pos="right")
    f.text(-4.7, 15, "O$_3$ gives", color=STAR, pos="left")
    f.text(-4.7, 10.6, "an excited atom", color=STAR, pos="left")


def bump(x, m, w):
    return np.exp(-((x - m) / w) ** 2 / 2)


def edge(x, m, w):
    return 1 / (1 + np.exp((x - m) / w))


@figure("p9-12-check-which-colours-count", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three panels for the invented gases A, B and C, with the wavelength from 270 to 380 nanometres. In all three the light begins near 310. Gas A has its shadow around 285 and a yield of 1. Gas B has its shadow around 350 and a yield of 0.6. Gas C has a shadow that falls slowly from 300 on, and a yield that falls near 340.")
def colours_count(c):
    """P9, Chapter 12, fig:chp-check-colours. All curves are invented."""
    page(c, FULL, 2.7)
    x = np.linspace(270, 380, 221)
    sun = 1 - edge(x, 316, 3.5)
    gases = (("A", bump(x, 283, 8), np.ones_like(x)), ("B", bump(x, 350, 13), 0.6 * np.ones_like(x)), ("C", np.where(x < 300, 1, np.exp(-np.maximum(x - 300, 0) / 45)), edge(x, 334, 3.5)))
    for k, (name, s, y) in enumerate(gases):
        x0 = 0.75 + 4.35 * k
        f = Plot(c, (x0, 1.25, x0 + 3.85, 4.9), (270, 380), (0, 1.1))
        f.axes(xticks=(280, 310, 340, 370), yticks=(0, 1) if k == 0 else (), xlabel="wavelength, nm")
        f.points(x, sun, color=STAR, width=2.0)
        f.points(x, s, color=OZO, width=2.0, dash="dashed")
        f.points(x, y, color=DONE, width=2.0, dash="dotted")
        words(c, x0 + 1.95, 5.35, "\\textbf{gas " + name + "}")
    for x0, text, color, dash in ((2.2, "photons", STAR, "solid"), (5.9, "shadow", OZO, "dashed"), (9.4, "yield", DONE, "dotted")):
        c.segment((x0, 6.3), (x0 + 0.9, 6.3), color=color, width=2.0, dash=dash)
        words(c, x0 + 1.05, 6.3, text, pos="right", color=color)


@figure("p9-12-a-layer-that-mends", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Eight bars for the oxygen that the light breaks more often when a tenth of the ozone is gone: 1 percent at 50 kilometres, 2 at 45, 5 at 40, 8 at 35, 12 at 30, 19 at 25, 29 at 20 and 39 at 15.")
def mends(c):
    """P9, Chapter 12, fig:chp-mends."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.2, 1.25, 11.5, 6.4), (0, 40), (12, 53))
    f.axes(xticks=(0, 10, 20, 30, 40), yticks=(15, 20, 25, 30, 35, 40, 45, 50), xlabel="more oxygen broken, percent", ylabel="height, km")
    for z in range(15, 51, 5):
        r = (light(z, 0.9) * S2).sum() / (light(z) * S2).sum() * 100 - 100
        (x0, y0), (x1, y1) = f.at(0, z - 1.7), f.at(r, z + 1.7)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(OXY, 0.5), color=OXY, width=1.0)
        words(c, x1 + 0.12, (y0 + y1) / 2, f"{r:.0f}", pos="right")


@figure("p9-12-street-at-noon", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Four bars by powers of ten for the events in a cubic centimetre and second. Nitrogen dioxide breaks: 3.9 times ten to the 9. Ozone breaks and is made again: 4 times ten to the 8. Ozone gives an excited atom: 3.2 times ten to the 7. Two radicals are born: 3.5 times ten to the 6.")
def street(c):
    """P9, Chapter 12, fig:chp-street. 20 ppb of NO2 and 40 ppb of O3 in 2.46e19 molecules, with J = 8e-3, 4.2e-4 and 3.29e-5 and the share 0.108."""
    page(c, FULL, 2.5)
    f = Plot(c, (5.6, 1.25, 12.5, 5.9), (6, 10), (0, 4))
    f.axes(xticks=(6, 7, 8, 9, 10), fx=ten, xlabel="events for each cm$^3$ and second")
    rows = (("NO$_2$ breaks, ozone is made", 3.9e9, "ring", OZO), ("O$_3$ breaks, and is made again", 4e8, "ring", OZO), ("O$_3$ gives an excited atom", 3.2e7, "", STAR), ("two radicals are born", 3.5e6, "", DONE))
    for k, (name, v, _, color) in enumerate(rows):
        (x0, y0), (x1, y1) = f.at(6, 3.2 - k), f.at(math.log10(v), 3.85 - k)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(color, 0.5), color=color, width=1.0)
        words(c, 5.4, (y0 + y1) / 2, name, pos="left")
        e = math.floor(math.log10(v))
        words(c, x1 + 0.12 if k else x1 - 0.15, (y0 + y1) / 2, f"{v / 10**e:.2g} $\\times$ 10$^{e}$", pos="right" if k else "left")


@figure("p9-12-problem-read-a-floor", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="The height from 0 to 70 kilometres against the share of the light that is left, for the colours A, B, C and D. Curves A, B and C cross the dashed line at 37 percent at 45, 35 and 21 kilometres. Curve D reaches the ground with 0.9.")
def read_floor(c):
    """P9, Chapter 12, fig:chp-problem-floor. The colours are 255, 290, 305 and 325 nm."""
    page(c, FULL, 3.3)
    f = share_axes(c, (1.0, 1.25, 12.6, 7.5), 70)
    for z in range(10, 71, 10):
        f.level(z, color="#E5E7EB", width=0.6, dash="solid")
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        f.upright(v, color="#E5E7EB", width=0.6, dash="solid")
    f.upright(math.exp(-1))
    f.text(math.exp(-1), 72.6, "37 percent", color=GREY)
    for name, nm in (("A", 255), ("B", 290), ("C", 305), ("D", 325)):
        y = np.exp(-depth(nm))[:141]
        f.points(y, HEIGHTS[:141], color=INK, width=2.0)
        z = {"A": 49, "B": 40, "C": 27, "D": 8}[name]
        x = float(np.interp(z, HEIGHTS[:141], y))
        f.text(x - 0.03, z + 1.2, "\\textbf{" + name + "}")


@figure("p9-12-problem-another-planet", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The shadow of the invented gas X by powers of ten against the wavelength from 200 to 350 nanometres. A straight line goes from ten to the minus 18 at 200 to ten to the minus 21 at 350.")
def planet(c):
    """P9, Chapter 12, fig:chp-problem-planet. Invented: 10^-18 cm2 at 200 nm, a tenth for each 50 nm."""
    page(c, FULL, 2.5)
    f = Plot(c, (1.45, 1.25, 12.6, 5.5), (190, 360), (-21.4, -17.6))
    f.axes(xticks=(200, 250, 300, 350), yticks=(-21, -20, -19, -18), fy=ten, xlabel="wavelength, nm", ylabel="shadow of one molecule of X, cm$^2$")
    for v in (-21, -20, -19, -18):
        f.level(v, color="#E5E7EB", width=0.6, dash="solid")
    for v in (200, 250, 300, 350):
        f.upright(v, color="#E5E7EB", width=0.6, dash="solid")
    f.curve(lambda x: -18 - (x - 200) / 50, color=INK, width=2.0)
    f.text(320, -18.9, "invented", color=GREY)
