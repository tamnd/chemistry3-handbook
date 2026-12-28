"""P9, Chapter 3: maps of levels, valleys and streams. Up is energy, and there is no axis to the right."""

from _p9_glo import (
    BAD,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    LIGHT,
    PALE,
    STAR,
    Plot,
    bold,
    card,
    figure,
    heat,
    light,
    np,
    page,
    shares,
    star,
    state,
    stream,
    thousands,
    tint,
    words,
)

COLOURS = "real"


@figure("p9-03-up-high-down-low", size=(FULL, 3.5), aspect="auto", kind="energy-profile",
        alt="Two equal valleys, the upper one pushed to the right. Step 1, light goes straight up from the floor of the lower valley to the side of the upper one. Step 2, a wavy arrow goes down to its floor. Step 3, light goes straight down to the side of the lower valley. "
            "Step 4, a wavy arrow goes down to its floor. At the right a bar for the photon that went in, made of the photon that comes out and two pieces of heat.")
def up_down(c):
    """P9, Chapter 3, fig:glo-up-down. The moving form is interactive/up-high-down-low."""
    page(c, FULL, 3.5)
    bend, a, b, low, high = 0.3, 3.4, 5.6, 0.75, 5.1
    side = bend * (b - a) ** 2
    for x0, y0, name, color in ((a, low, "S$_0$", INK), (b, high, "S$_1$", STAR)):
        x = np.linspace(x0 - 3.05, x0 + 3.05, 80)
        c.path(list(zip(x, y0 + bend * (x - x0) ** 2, strict=True)), color=color, width=1.8)
        for k in range(5):
            r = 0.14 + 0.44 * k
            w = (r / bend) ** 0.5
            c.segment((x0 - w, y0 + r), (x0 + w, y0 + r), color=color, width=0.6)
        words(c, x0 + 3.2, y0 + bend * 3.05**2, name, pos="right", color=color)
    f = 0.14
    light(c, (a, low + f), (a, high + side), color=LIGHT, width=2.4)
    heat(c, (a + 0.16, high + side - 0.08), (b - 0.3, high + f + 0.05), color=HEAT, amp=0.1)
    light(c, (b, high + f), (b, low + side), color=GLOW, width=2.4)
    heat(c, (b - 0.16, low + side - 0.08), (a + 0.3, low + f + 0.05), color=HEAT, amp=0.1)
    star(c, b + 0.32, high + 0.33, 0.15)
    for k, (x, y, color) in enumerate(((a - 0.32, 3.6, LIGHT), (4.85, 6.35, HEAT), (b + 0.32, 3.6, GLOW), (4.85, 2.05, HEAT))):
        words(c, x, y, bold(str(k + 1)), color=color)
    whole = high - low
    parts = ((whole - side, GLOW, "photon out"), (side, HEAT, "second cooling"), (side, HEAT, "first cooling"))
    y = low + f
    for h, color, name in parts:
        c.polygon([(9.9, y), (10.7, y), (10.7, y + h), (9.9, y + h)], fill=tint(color, 0.6), color=color, width=1.0)
        words(c, 10.85, y + h / 2, name, pos="right", color=color)
        y += h
    light(c, (9.6, low + f), (9.6, y), color=LIGHT, width=2.0)
    words(c, 9.6, y + 0.35, "photon in", color=LIGHT)


@figure("p9-03-rungs-above-and-below", size=(FULL, 3.2), aspect="auto", kind="energy-profile",
        alt="Left: a ladder of four rungs for S0 and one for S1. Four arrows go up from the lowest rung of S0 to the four rungs of S1, and four arrows go down from the lowest rung of S1 to the four rungs of S0. "
            "Right: the lines on an axis of wavenumbers. The ways up stand at 20,000, 21,200, 22,400 and 23,600. The ways down stand at 20,000, 18,800, 17,600 and 16,400, with the same four strengths.")
def rungs(c):
    """P9, Chapter 3, fig:glo-rungs."""
    page(c, FULL, 3.2)
    low, high, d = 1.0, 5.0, 0.55
    step = [d * k for k in range(1, 4)]
    state(c, 0.75, 6.0, low, "S$_0$", rungs=step)
    state(c, 0.75, 6.0, high, "S$_1$", color=STAR, rungs=step)
    for k in range(4):
        light(c, (1.1 + 0.55 * k, low), (1.1 + 0.55 * k, high + d * k), color=LIGHT, width=1.6)
        light(c, (3.9 + 0.55 * k, high), (3.9 + 0.55 * k, low + d * k), color=GLOW, width=2.2)
    words(c, 1.95, 7.2, "ways up", color=LIGHT)
    words(c, 4.75, 7.2, "ways down", color=GLOW)
    f = Plot(c, (7.1, 1.3, 13.1, 5.6), (15500, 24500), (0, 0.38))
    f.axes(xticks=(16000, 18000, 20000, 22000, 24000), fx=thousands, xlabel="wavenumber, cm$^{-1}$", left=False)
    s = shares(1.5)
    assert [round(100 * v) for v in s[:4]] == [22, 33, 25, 13]
    f.upright(20000, 0, 0.38)
    words(c, f.at(20000, 0)[0], 5.95, "$E_{00}$")
    for k in range(4):
        for sign, color, w in ((1, LIGHT, 1.8), (-1, GLOW, 3.2)):
            x = f.at(20000 + sign * 1200 * k, 0)[0] + (0.06 * sign if k == 0 else 0)
            c.segment((x, 1.3), (x, f.at(0, s[k])[1]), color=color, width=w)
    words(c, f.at(17400, 0)[0], 6.6, "to the red", color=GLOW)
    words(c, f.at(22600, 0)[0], 6.6, "to the blue", color=LIGHT)


@figure("p9-03-two-ways-up-one-way-down", size=(FULL, 3.3), aspect="auto", kind="energy-profile",
        alt="Three states, S0, S1 and S2, with thin rungs above each. A violet arrow goes from S0 to S2, and a long wavy arrow leads from there to the lowest rung of S1. A blue arrow goes from S0 to an upper rung of S1, and a short wavy arrow leads to the same lowest rung. From this rung one arrow of light goes down.")
def two_ways(c):
    """P9, Chapter 3, fig:glo-two-ways."""
    page(c, FULL, 3.3)
    d = [0.3, 0.6, 0.9, 1.2]
    state(c, 1.2, 12.3, 0.8, "S$_0$", rungs=d)
    state(c, 1.2, 12.3, 4.3, "S$_1$", color=STAR, rungs=d)
    state(c, 1.2, 6.2, 6.4, "S$_2$", color=BAD, rungs=d[:3])
    light(c, (2.1, 0.8), (2.1, 7.0), color="#5B2BB8", width=2.6)
    words(c, 2.3, 2.9, "violet in", pos="right", color="#5B2BB8")
    heat(c, (2.35, 6.95), (7.7, 4.45), turns=9, width=1.6)
    light(c, (5.0, 0.8), (5.0, 5.2), color=GLOW, width=2.6)
    words(c, 5.2, 2.9, "blue in", pos="right", color=GLOW)
    heat(c, (5.2, 5.12), (7.6, 4.36), turns=4, width=1.6)
    star(c, 8.0, 4.52, 0.2)
    words(c, 8.35, 6.1, "both rest here", pos="right", color=STAR)
    c.segment((8.3, 5.95), (8.05, 4.78), color=STAR, width=0.7)
    light(c, (9.0, 4.3), (9.0, 1.4), color="#0E7490", width=3.4)
    words(c, 9.25, 2.9, "one glow, whichever", pos="right", color="#0E7490")
    words(c, 9.25, 2.45, "way it came", pos="right", color="#0E7490")
    words(c, 6.6, 7.35, "heat goes to the neighbours", pos="right", color=HEAT)


@figure("p9-03-race-from-the-second-floor", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="A wide stream of 10,000 molecules leaves the state S2. Nearly all of it, 9,995 molecules, flows down to S1 in a picosecond. A thin stream of 5 molecules turns away as light from S2. From S1 the glow begins and takes nanoseconds.")
def race(c):
    """P9, Chapter 3, fig:glo-race."""
    page(c, FULL, 2.9)
    share = 5e8 / (5e8 + 1e12)
    assert round(10000 * share) == 5
    card(c, 0.3, 3.2, 2.5, 6.4, color=BAD, fill=tint(BAD, 0.92))
    words(c, 1.4, 5.35, bold("S$_2$"), color=BAD)
    words(c, 1.4, 4.75, "10,000")
    words(c, 1.4, 4.3, "molecules")
    stream(c, 2.5, 4.7, 8.6, 2.5, 2.0, HEAT, 0.6)
    stream(c, 2.5, 5.85, 8.6, 6.3, 0.14, GLOW, 0.3)
    words(c, 6.3, 6.75, "light from S$_2$", color=GLOW)
    words(c, 9.3, 6.4, bold("5") + " (drawn wider)", pos="right", color=GLOW)
    words(c, 9.3, 5.92, "5 $\\times$ 10$^8$ s$^{-1}$", pos="right", color=GLOW)
    words(c, 5.4, 3.62, "no light, 1 $\\times$ 10$^{12}$ s$^{-1}$")
    card(c, 9.3, 1.1, 13.0, 3.9, color=STAR, fill=tint(STAR, 0.9))
    words(c, 11.15, 3.35, bold("S$_1$"), color=STAR)
    words(c, 11.15, 2.8, bold("9,995") + " molecules")
    words(c, 11.15, 2.2, "a wide gap below:")
    words(c, 11.15, 1.72, "now light has time")


@figure("p9-03-known-exceptions", size=(FULL, 3.5), aspect="auto", kind="energy-profile",
        alt="Three maps of states. A usual dye goes up to S2, slides without light to S1 and glows from there: it keeps both rules. Azulene goes up to S2 and glows from S2. Its gap between S2 and S1 is 14,000 per centimetre, and from S1 it falls without light: it breaks Kasha's rule. "
            "Benzene vapour goes up to two heights in S1. From the low one it glows, from the high one it takes other ways: it breaks the rule of Vavilov.")
def exceptions(c):
    """P9, Chapter 3, fig:glo-exceptions."""
    page(c, FULL, 3.5)
    for k, (name, end, color) in enumerate((("a usual dye", "keeps both rules", INK), ("azulene", "breaks Kasha's rule", BAD), ("benzene vapour", "breaks Vavilov's rule", BAD))):
        x = 0.35 + 4.45 * k
        words(c, x + 2.1, 8.4, bold(name))
        words(c, x + 2.1, 0.45, end, color=color)
        if k:
            c.segment((x - 0.22, 0.2), (x - 0.22, 8.6), color=PALE, width=0.8)
    s0 = 1.35

    def level(x, y, name, color=INK, rungs=()):
        state(c, x + 0.65, x + 3.9, y, name, color=color, rungs=rungs)

    x = 0.35
    level(x, s0, "S$_0$")
    level(x, 5.2, "S$_1$", STAR)
    level(x, 6.6, "S$_2$", BAD)
    light(c, (x + 1.2, s0), (x + 1.2, 6.6), color=LIGHT, width=2.4)
    heat(c, (x + 1.5, 6.55), (x + 2.6, 5.3), turns=3)
    light(c, (x + 3.0, 5.2), (x + 3.0, s0), color=GLOW, width=2.8)
    words(c, x + 3.15, 3.3, "glow", pos="right", color=GLOW)
    x = 4.8
    level(x, s0, "S$_0$")
    level(x, 4.1, "S$_1$", STAR)
    level(x, 7.1, "S$_2$", BAD)
    light(c, (x + 1.1, s0), (x + 1.1, 7.1), color=LIGHT, width=2.4)
    light(c, (x + 1.7, 7.1), (x + 1.7, s0), color=GLOW, width=2.8)
    words(c, x + 1.85, 5.0, "glow", pos="right", color=GLOW)
    heat(c, (x + 3.0, 4.05), (x + 3.0, s0 + 0.08), turns=5)
    words(c, x + 3.2, 2.8, "quick", pos="right", color=HEAT)
    c.arrow((x + 3.0, 5.35), (x + 3.0, 7.0), color=GREY, width=0.9)
    c.arrow((x + 3.0, 5.75), (x + 3.0, 4.2), color=GREY, width=0.9)
    words(c, x + 2.85, 6.4, "14,000", pos="left", color=GREY)
    words(c, x + 2.85, 5.95, "cm$^{-1}$", pos="left", color=GREY)
    x = 9.25
    level(x, s0, "S$_0$")
    level(x, 4.7, "S$_1$", STAR, [0.45 * k for k in range(1, 6)])
    light(c, (x + 1.0, s0), (x + 1.0, 4.7), color=LIGHT, width=2.4)
    light(c, (x + 1.45, 4.7), (x + 1.45, s0), color=GLOW, width=2.8)
    words(c, x + 1.6, 3.7, "glow", pos="right", color=GLOW)
    light(c, (x + 2.75, s0), (x + 2.75, 6.95), color="#5B2BB8", width=2.4)
    heat(c, (x + 3.35, 6.9), (x + 3.35, s0 + 0.08), turns=9)
    words(c, x + 2.35, 7.5, "still shaking, other ways", color=HEAT)


@figure("p9-03-summary-the-lowest-step", size=(FULL, 3.2), aspect="auto", kind="energy-profile",
        alt="Three arrows of light go up from S0 to three heights. From each height a wavy arrow of heat leads to the lowest rung of S1, a long one from the highest place and a short one from the lowest. From this one rung a fan of arrows goes down as the glow.")
def summary(c):
    """P9, Chapter 3, fig:glo-summary."""
    page(c, FULL, 3.2)
    d = [0.35 * k for k in range(1, 5)]
    state(c, 1.1, 12.6, 0.8, "S$_0$", rungs=d[:3])
    state(c, 1.1, 12.6, 4.0, "S$_1$", color=STAR, rungs=d)
    state(c, 1.1, 5.6, 6.3, "S$_2$", color=BAD, rungs=d[:3])
    for x, y, color, turns, end in ((1.6, 7.35, "#5B4B6E", 11, 4.62), (2.9, 6.3, "#5B2BB8", 8, 4.32), (4.5, 4.7, GLOW, 5, 4.07)):
        light(c, (x, 0.8), (x, y), color=color, width=2.4)
        heat(c, (x + 0.2, y - 0.03), (7.6, end), turns=turns)
    star(c, 7.95, 4.24, 0.21)
    words(c, 4.2, 7.75, "anywhere up", pos="center", color=LIGHT)
    words(c, 7.95, 6.25, "one place to rest", color=STAR)
    c.segment((7.95, 6.0), (7.95, 4.5), color=STAR, width=0.7)
    for k, w in enumerate((2.4, 3.4, 2.0)):
        light(c, (8.9 + 0.5 * k, 4.0), (8.9 + 0.5 * k, 0.8 + 0.35 * k), color="#0E7490", width=w)
    words(c, 10.35, 2.75, "one glow", pos="right", color="#0E7490")
    words(c, 6.35, 5.95, "heat", color=HEAT)
