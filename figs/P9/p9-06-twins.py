"""P9, Chapter 6: two molecules of one kind that hold together only while one of them is excited, and the fibre that feels oxygen."""

from _p9_qch import (
    BACK,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    LIGHT,
    PALE,
    PART,
    STAR,
    WARM,
    WIDE,
    Plot,
    ball,
    bold,
    card,
    dot,
    figure,
    heat,
    light,
    np,
    page,
    part,
    ring,
    rows,
    tint,
    words,
)

COLOURS = "real"
PAIR = "#0F766E"                          # the light of the pair


def bell(x, m, s):
    return np.exp(-((x - m) ** 2) / (2 * s**2))


def one(x):
    """The band of one molecule with its steps, a sketch. Only the first peak, 374 nm, is a measured place."""
    return sum(h * bell(x, m, 4.6) for m, h in ((374, 1.0), (385, 0.72), (395, 0.6), (410, 0.26)))


def two(x):
    """The band of the pair without steps, a sketch around 475 nm."""
    return bell(x, 475, 32)


@figure("p9-06-two-molecules-one-glow", size=(FULL, 3.5), aspect="auto", kind="energy-profile",
        alt="Energy against the distance of two flat molecules, a sketch. The lower curve for two dark molecules is flat at a large distance and climbs steeply at a small one. The upper curve, with one of the two excited, has a valley at a small distance. At a large distance a long blue arrow goes down, the light of one molecule. From the valley a shorter green arrow goes down to the steep part of the lower curve, the light of the pair. A grey arrow on the lower curve points outward: they fly apart.")
def pair(c):
    """P9, Chapter 6, fig:qch-excimer. A sketch: a valley above, a slope below."""
    page(c, FULL, 3.5)
    p = Plot(c, (1.3, 0.95, 10.2, 8.2), (0.9, 5), (0, 10))
    p.axes(ylabel="energy", xlabel="distance of the two molecules")

    def low(r):
        return 1.0 + 1.7 * np.exp(-(r - 1.7) / 0.28)

    def high(r):
        return 8.0 - 2.0 * (1 - (1 - np.exp(-1.9 * (r - 1.7))) ** 2)

    p.curve(low, 1.36, 5, color=INK, width=2.0)
    p.curve(high, 1.31, 5, color=STAR, width=2.0)
    light(c, p.at(4.35, high(4.35) - 0.05), p.at(4.35, low(4.35) + 0.12), color=GLOW, width=2.6)
    light(c, p.at(1.7, high(1.7) - 0.05), p.at(1.7, low(1.7) + 0.12), color=PAIR, width=2.6)
    c.arrow(p.at(2.02, 2.05), p.at(2.75, 1.45), color=HEAT, width=1.4)
    p.text(2.85, 1.95, "they fly apart", pos="right", color=HEAT)
    p.text(4.25, 4.7, "light of one", pos="left", color=GLOW)
    p.text(1.82, 4.7, "light of the pair", pos="right", color=PAIR)
    for x, on, y in ((10.75, True, 6.75), (10.75, False, 1.65)):
        for k, dx in enumerate((0, 1.9)):
            ball(c, x + dx, y, 0.3, excited=on and k == 0)
    words(c, 11.7, 7.45, "far apart")
    words(c, 11.7, 0.95, "far apart, dark")
    ball(c, *p.at(1.55, 9.35), 0.3, excited=True)
    ball(c, p.at(1.55, 9.35)[0] + 0.62, p.at(1.55, 9.35)[1], 0.3)
    words(c, p.at(1.55, 9.35)[0] + 1.15, p.at(1.55, 9.35)[1], "held together", pos="right", color=STAR)


@figure("p9-06-second-band-grows", size=(FULL, 2.9), aspect="auto", kind="spectrum",
        alt="A sketch of three spectra of the glow from 350 to 600 nanometres, each with the same height at 374. All three have the same narrow peaks between 350 and 425. A broad band without steps around 475 is not there in the weakest solution, small in the middle one and high in the strongest one.")
def grows(c):
    """P9, Chapter 6, fig:qch-second-band. A sketch. Measured places are 374 and 475 nm only."""
    page(c, FULL, 2.9)
    p = Plot(c, (0.9, 1.25, 9.6, 6.6), (345, 600), (0, 1.15))
    p.axes((350, 400, 450, 500, 550, 600), (), "wavelength, nm", "glow, first peak set to 1")
    for h, color, w in ((0.75, PAIR, 2.0), (0.375, "#5EAAA3", 1.6), (0.0, GLOW, 1.6)):
        p.curve(lambda x, h=h: one(x) + h * two(x), color=color, width=w)
    p.text(424, 1.07, "steps: one molecule", pos="right", color=GLOW)
    c.segment(p.at(376, 1.05), p.at(421, 1.07), color=GLOW, width=0.7)
    for y, t, color in ((0.75, "strong", PAIR), (0.375, "half as strong", "#3F8F88"), (0.03, "weak", GLOW)):
        words(c, 9.8, p.at(0, y)[1], t, pos="right", color=color)
    p.text(520, 0.85, "no steps:", pos="right", color=PAIR)
    p.text(520, 0.75, "the pair", pos="right", color=PAIR)
    p.text(552, 1.07, "sketch", pos="right", color=GREY)


@figure("p9-06-check-new-band", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="Four plots of two invented dyes, E left and F right, each at a weak and at a strong concentration. Upper row, light taken in, divided by the concentration: for E both curves lie on each other. For F the strong solution has a second band at longer wavelengths. Lower row, the glow: for both dyes the strong solution has a new broad band at longer wavelengths.")
def new_band(c):
    """P9, Chapter 6, fig:qch-check-new-band. Invented."""
    page(c, FULL, 3.4)
    for n, x0 in enumerate((0.6, 7.6)):
        up = Plot(c, (x0, 4.75, x0 + 5.6, 7.5), (300, 600), (0, 1.15))
        dn = Plot(c, (x0, 1.0, x0 + 5.6, 3.75), (300, 600), (0, 1.15))
        up.axes((300, 400, 500, 600), (), "", "")
        dn.axes((300, 400, 500, 600), (), "wavelength, nm", "")

        def taken(x):
            return bell(x, 345, 10) + 0.6 * bell(x, 325, 11)

        def glow(x):
            return bell(x, 385, 9) + 0.6 * bell(x, 407, 11)

        up.curve(lambda x, n=n, taken=taken: taken(x) + (0.35 * bell(x, 398, 16) if n else 0), color=LIGHT, width=2.2)
        up.curve(taken, color=GREY, width=1.2, dash="dashed")
        dn.curve(lambda x, glow=glow: glow(x) + 0.55 * bell(x, 490, 30), color=PAIR, width=2.2)
        dn.curve(glow, color=GREY, width=1.2, dash="dashed")
        words(c, x0 + 0.1, 8.1, bold("dye " + "EF"[n]), pos="right")
        up.text(595, 1.0, "light taken in", pos="left", color=LIGHT)
        up.text(595, 0.8, "for each molecule", pos="left", color=LIGHT)
        dn.text(595, 1.0, "glow", pos="left", color=PAIR)
        c.segment((x0 + 1.9, 8.1), (x0 + 2.5, 8.1), color=INK, width=2.2)
        words(c, x0 + 2.6, 8.1, "strong", pos="right")
        c.segment((x0 + 4.0, 8.1), (x0 + 4.6, 8.1), color=GREY, width=1.2, dash="dashed")
        words(c, x0 + 4.7, 8.1, "weak", pos="right", color=GREY)


@figure("p9-06-fibre-with-a-clock", size=(FULL, 2.8), aspect="auto", kind="apparatus",
        alt="A glass fibre from a box with a lamp and a clock to a tip with a coat of dye. A violet arrow runs to the tip and an orange arrow comes back. Small red squares, the oxygen, move around the tip and into the coat. Below, a flash at time zero and two tails of glow: a long one with little oxygen and a short one with much oxygen.")
def fibre(c):
    """P9, Chapter 6, fig:qch-fibre. A drawing, not to scale."""
    page(c, FULL, 2.8)
    card(c, 0.2, 4.1, 3.2, 6.8)
    words(c, 1.7, 6.25, bold("lamp"), color=LIGHT)
    words(c, 1.7, 5.45, "eye for light")
    words(c, 1.7, 4.65, bold("clock"), color=STAR)
    c.polygon([(3.2, 5.05), (10.2, 5.05), (10.2, 5.85), (3.2, 5.85)], fill="#EAF3FB", color=INK, width=1.0, layer=BACK)
    c.polygon([(10.2, 5.05), (10.75, 5.05), (10.75, 5.85), (10.2, 5.85)], fill=tint(STAR, 0.5), color=STAR, width=1.0, layer=BACK)
    light(c, (3.5, 5.62), (9.9, 5.62), color=LIGHT, width=2.0)
    light(c, (9.9, 5.27), (3.5, 5.27), color=STAR, width=2.0)
    words(c, 6.7, 6.25, "flash goes in", color=LIGHT)
    words(c, 6.7, 4.6, "late glow comes back", color=STAR)
    words(c, 10.5, 4.6, "coat with dye", color=STAR)
    for x, y in ((11.3, 6.4), (12.2, 5.9), (11.5, 5.4), (12.6, 5.1), (12.9, 6.5), (10.55, 5.6), (11.9, 4.7)):
        part(c, x, y, 0.12)
    words(c, 12.1, 7.0, "oxygen", color=PART)
    for x0, tau, name in ((0.8, 1.15, "little oxygen: a long tail"), (7.5, 0.38, "much oxygen: a short tail")):
        p = Plot(c, (x0, 0.85, x0 + 5.4, 3.0), (0, 5.4), (0, 1.1))
        p.axes((), (), "time after the flash", "")
        p.curve(lambda u, tau=tau: np.exp(-u / tau), color=STAR, width=2.0)
        p.text(5.3, 0.95, name, pos="left")


def fits():
    """The constants of the open archive for fibre 1: temperature, height, k, rest."""
    return {float(r["temperature_c"]): (float(r["i0_us"]), float(r["k_per_mmhg"]), float(r["rest_us"])) for r in rows("oxygen-fibre", "extract", "fits.csv") if r["fibre"] == "1"}


def tau(p, q):
    a, k, f = q
    return a / (1 + k * p) + f


@figure("p9-06-lifetime-against-oxygen", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The lifetime of the glow of a fibre in microseconds against the pressure of oxygen from 0 to 160 millimetres of mercury. Filled dots and curves for two temperatures. At 24.9 degrees the curve falls from 94 through 48 at 20 to 16.5 at 150. The curve at 34.6 degrees lies below it and ends near 13.")
def against(c):
    """P9, Chapter 6, fig:qch-lifetime-oxygen. Dots and fits: data/P9/oxygen-fibre."""
    page(c, FULL, 3.1)
    p = Plot(c, (1.3, 1.25, 10.3, 7.0), (0, 160), (0, 100))
    p.axes((0, 20, 40, 60, 80, 100, 120, 140, 160), (0, 20, 40, 60, 80, 100), "pressure of oxygen, mmHg", "lifetime of the glow, \\textmu s")
    q = fits()
    for t, color in ((24.94, GLOW), (34.56, WARM)):
        p.curve(lambda u, t=t: tau(u, q[t]), color=color, width=1.4)
        for r in rows("oxygen-fibre", "extract", "steps.csv"):
            if float(r["temperature_c"]) == t:
                dot(c, *p.at(float(r["pressure_mmhg"]), float(r["lifetime_us"])), color=color, r=0.09)
    assert abs(tau(20, q[24.94]) - 47.9) < 0.1 and abs(tau(150, q[24.94]) - 16.5) < 0.05
    p.show("24.9 °C", (44, 51), 26, tau(26, q[24.94]) + 1.0, color=GLOW, pos="right")
    c.segment(p.at(21, 20), p.at(24, tau(24, q[34.56]) - 1.2), color=WARM, width=0.7)
    p.text(19, 14, "34.6 °C")
    p.text(158, 92, "dots: mean of ten readings", pos="left", color=GREY)
    p.text(158, 84, "curves: fit of the archive", pos="left", color=GREY)
    words(c, 10.5, p.at(0, tau(20, q[24.94]))[1] + 1.2, bold("steep:"), pos="right")
    words(c, 10.5, p.at(0, tau(20, q[24.94]))[1] + 0.7, "a good ruler", pos="right")
    words(c, 10.5, p.at(0, 16)[1] + 0.5, bold("flat:"), pos="right")
    words(c, 10.5, p.at(0, 16)[1], "a bad ruler", pos="right")


@figure("p9-06-same-time-two-pressures", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A part of the last plot from 0 to 40 millimetres of mercury. A dashed level line at 47.9 microseconds meets the curve of 34.6 degrees at 15 and the curve of 24.9 degrees at 20.")
def same(c):
    """P9, Chapter 6, fig:qch-two-pressures."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.3, 1.25, 10.0, 6.2), (0, 40), (20, 100))
    p.axes((0, 10, 20, 30, 40), (20, 40, 60, 80, 100), "pressure of oxygen, mmHg", "lifetime of the glow, \\textmu s")
    q = fits()
    p.level(47.9, 0, 40)
    for t, color, name, where in ((24.94, GLOW, "24.9 °C", 34), (34.56, WARM, "34.6 °C", 26)):
        a, k, f = q[t]
        x = (a / (47.9 - f) - 1) / k
        assert abs(x - (20 if t < 30 else 15.5)) < 0.1
        p.curve(lambda u, t=t: tau(u, q[t]), color=color, width=1.8)
        p.upright(x, 20, 47.9, color=color, width=1.3)
        dot(c, *p.at(x, 47.9), color=color, r=0.13)
        p.text(x + (0.7 if t < 30 else -0.7), 25, "20" if t < 30 else "15", pos="right" if t < 30 else "left", color=color)
        words(c, 10.2, p.at(0, tau(40, q[t]))[1] + (0.12 if t < 30 else -0.12), name, pos="right", color=color)
    words(c, 10.2, p.at(0, 47.9)[1], "one reading, 47.9 \\textmu s", pos="right")
