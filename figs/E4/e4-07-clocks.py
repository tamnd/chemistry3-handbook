"""E4, Chapter 7: glasses, reaches of clocks, two clocks in one grain, and doors that shut. Half-lives from data/E4/uranium-and-rubidium,
the granite BD-363 from Sutter 1994. The other rocks and grains are invented."""

from _e4_rbd import (
    BAD,
    BLACK,
    FILL,
    FULL,
    GREY,
    INK,
    LEAF,
    MARK,
    PALE,
    W,
    Plot,
    blob,
    bold,
    card,
    cross,
    figure,
    lines,
    math,
    np,
    page,
    ring,
    ten,
    tint,
    way,
    words,
)
from _e4_wcl import ARGON, CARBON, HALF, LEAD, RATE, STRONTIUM, ga, glass, grown, spot, zircon


@figure("e4-07-four-clocks", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Five bars on a scale of years that runs from 1 year to a million million years in powers of ten. Rubidium-87 reaches from 72 million to 495 thousand million years, uranium-238 from 6.4 million to 44.5 thousand million, uranium-235 from 1 million to 7 thousand million, potassium-40 from 1.8 million to 12.4 thousand million, and carbon-14 from 8 to 57,000 years. A dashed line marks the age of the Earth.")
def reach(c):
    """E4, Chapter 7, fig:wcl-four-clocks."""
    page(c, FULL, 3.0)
    p = Plot(c, (2.6, 1.1, 13.1, 6.7), (0, 12), (0, 5))
    for k in range(1, 13):
        p.line((k, 0), (k, 5), color=PALE, width=0.4)
    c.segment((2.6, 1.1), (13.1, 1.1), width=0.8)
    words(c, 7.85, 0.3, "years before today, in steps of a hundred")
    for k in range(0, 13, 2):
        words(c, p.at(k, 0)[0], 0.78, ten(k))
    u = p.at(math.log10(4.54e9), 0)[0]
    c.segment((u, 1.1), (u, 6.95), color=INK, width=1.1, dash="dashed", layer=MARK)
    words(c, u, 7.2, "age of the Earth")
    rows = (("$^{87}$Rb", "Rb", STRONTIUM, "72 million", 7.17e7, 4.953e11), ("$^{238}$U", "U238", LEAD, "6.4 million", 6.45e6, 4.453e10),
            ("$^{235}$U", "U235", LEAD, "1.0 million", 1.016e6, 7.016e9), ("$^{40}$K", "K", ARGON, "1.8 million", 1.80e6, 1.244e10),
            ("$^{14}$C", "C", CARBON, "8", 8.23, 56806))
    for k, (name, key, color, a, wa, wb) in enumerate(rows):
        lo, hi = -math.log(0.999) / RATE[key], math.log(1000) / RATE[key]
        assert abs(lo / wa - 1) < 0.01 and abs(hi / wb - 1) < 0.01, (key, lo, hi)
        y = 4.5 - k
        q, r = p.at(math.log10(lo), y - 0.3), p.at(math.log10(hi), y + 0.3)
        c.polygon([q, (r[0], q[1]), r, (q[0], r[1])], color=color, fill=tint(color, 0.6), width=1.2, layer=FILL)
        words(c, 0.2, p.at(0, y)[1], name, pos="right", color=color)
        words(c, q[0] - 0.12, p.at(0, y)[1], a, pos="left")
        if key == "C":
            words(c, r[0] + 0.12, p.at(0, y)[1], "57,000", pos="right")


@figure("e4-07-check-age-of-what", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four numbered cards with sentences. 1: The mica cooled below 300 degrees 278 Ma ago. 2: This granite is 300 Ma old. 3: Its zircons say that this sandstone is 1200 Ma old. 4: This zircon grew in a melt 1200 Ma ago.")
def sentences(c):
    """E4, Chapter 7, fig:wcl-check-age-of-what."""
    page(c, FULL, 2.5)
    for k, text in enumerate((["The mica cooled below", "300 degrees 278 Ma ago."], ["This granite is", "300 Ma old."], ["Its zircons say that this", "sandstone is 1200 Ma old."], ["This zircon grew in a", "melt 1200 Ma ago."])):
        x, y = 0.05 + 6.8 * (k % 2), 3.3 - 3.2 * (k // 2)
        card(c, x, y, x + 6.55, y + 2.9)
        c.circle((x + 0.75, y + 1.45), 0.36, color=INK, fill="white", width=1.2, layer=MARK)
        bold(c, x + 0.75, y + 1.45, str(k + 1))
        lines(c, x + 1.4, y + 1.72, text, step=0.52)


@figure("e4-07-an-hourglass-with-sand-below", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Two pairs of hourglasses. Left: at the start all sand is above and the lower half is empty, and one hour later some sand lies below. Right: at the start there is already dark sand below, and half an hour later the glass looks the same as in the first pair. The amount of sand below at the end is equal.")
def hourglass(c):
    """E4, Chapter 7, fig:wcl-hourglass."""
    page(c, FULL, 3.1)
    for k, (x0, title, old, say) in enumerate(((0.05, "story one", 0.0, "one hour"), (6.85, "story two", 0.25, "half an hour"))):
        card(c, x0, 0.1, x0 + 6.55, 7.75)
        words(c, x0 + 3.27, 7.35, title)
        glass(c, x0 + 1.55, 4.1, 1.15, 0.75 - old * 0.8, old, old=old, run=False)
        glass(c, x0 + 5.0, 4.1, 1.15, 0.4, 0.5, old=old)
        way(c, (x0 + 2.8, 4.1), (x0 + 3.75, 4.1), width=1.6)
        words(c, x0 + 3.27, 4.6, say)
        words(c, x0 + 1.55, 1.35, "the start")
        words(c, x0 + 5.0, 1.35, "found")
        words(c, x0 + 3.27, 0.6, ("empty below at the start", "dark: it was there at the start")[k])


def both(t, loss):
    """The two ages in Ga that a grain of t Ga shows when it lost a part of its lead today."""
    return ga((1 - loss) * grown(t, "U238"), "U238"), ga((1 - loss) * grown(t, "U235"), "U235")


@figure("e4-07-two-clocks-agree", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The age that a clock shows, against the true age of the grain, both from 0 to 4.5 thousand million years. A grain that stayed closed lies on the diagonal for both clocks. After a loss of 30 percent of the lead today the clock of uranium-238 lies far below the diagonal and that of uranium-235 less far. At a true age of 2.5 they show 1.85 and 2.17.")
def agree(c):
    """E4, Chapter 7, fig:wcl-two-clocks."""
    page(c, FULL, 3.2)
    p = Plot(c, (1.0, 1.1, 8.0, 7.3), (0, 4.5), (0, 4.5))
    p.axes(range(5), range(5), "true age in Ga", "age that a clock shows, in Ga")
    ts = np.linspace(0.001, 4.5, 91)
    p.line((0, 0), (4.5, 4.5), color=INK, width=1.6)
    for k, (color, dash) in enumerate(((LEAD, "dashed"), (LEAD, "solid"))):
        p.points(ts, [both(t, 0.3)[1 - k] for t in ts], color=color, width=1.9, dash=dash)
    a, b = both(2.5, 0.3)
    assert f"{a:.2f} {b:.2f}" == "1.85 2.17", (a, b)
    p.line((2.5, 0), (2.5, 2.5), color=GREY, width=0.8, dash="dotted")
    for v in (a, b):
        spot(c, p.at(2.5, v), LEAD, 0.1)
    ring(c, p.at(2.5, 2.5), INK, r=0.1)
    for k, (dash, color, text) in enumerate((("solid", INK, ["closed: both clocks", "on the diagonal"]), ("dashed", LEAD, ["$^{235}$U, 30 percent of", "the lead lost: 2.17"]), ("solid", LEAD, ["$^{238}$U, 30 percent of", "the lead lost: 1.85"]))):
        y = 6.6 - 1.55 * k
        c.segment((8.5, y), (9.2, y), color=color, width=1.9, dash=dash)
        lines(c, 9.4, y, text)
    lines(c, 8.5, 1.85, ["for a grain of 2.50 Ga"], color=GREY)
    words(c, W - 0.1, 0.35, "model", pos="left", color=GREY)


@figure("e4-07-lead-that-left", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three pairs of bars for a grain of 2.50 thousand million years. With no loss both clocks show 2.50. After a loss of 10 percent of the lead uranium-238 shows 2.29 and uranium-235 shows 2.40. After 30 percent they show 1.85 and 2.17. A dashed line marks the true age.")
def left(c):
    """E4, Chapter 7, fig:wcl-lead-that-left."""
    page(c, FULL, 2.7)
    p = Plot(c, (3.0, 1.0, 12.2, 6.2), (0, 2.6), (0, 3))
    p.axes((0, 0.5, 1, 1.5, 2, 2.5), (), "age that the clock shows, in Ga", "", left=True)
    for k, (loss, want) in enumerate(((0, "2.50 2.50"), (0.1, "2.29 2.40"), (0.3, "1.85 2.17"))):
        a, b = both(2.5, loss)
        assert f"{a:.2f} {b:.2f}" == want, (a, b)
        y = 2.5 - k
        words(c, 0.1, p.at(0, y)[1], ("no lead lost", "10 percent lost", "30 percent lost")[k], pos="right")
        for v, h, name, light in ((a, 0.19, "$^{238}$U", 0.75), (b, -0.19, "$^{235}$U", 0.45)):
            q, r = p.at(0, y + h - 0.16), p.at(v, y + h + 0.16)
            c.polygon([q, (r[0], q[1]), r, (q[0], r[1])], color=LEAD, fill=tint(LEAD, light), width=1.0, layer=FILL)
            words(c, q[0] + 0.15, (q[1] + r[1]) / 2, f"{name}: {v:.2f}", pos="right")
    c.segment(p.at(2.5, 0), p.at(2.5, 3.05), color=BAD, width=1.3, dash="dashed", layer=MARK)
    words(c, p.at(2.5, 0)[0], 6.5, "the true age, 2.50", color=BAD)


@figure("e4-07-check-do-they-agree", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three cards, each with a violet grain and two ratios. Grain A: lead-206 to uranium-238 is 0.544 and lead-207 to uranium-235 is 14.75. Grain B: 0.381 and 10.3. Grain C: 0.262 and 3.38.")
def three(c):
    """E4, Chapter 7, fig:wcl-check-agree."""
    page(c, FULL, 2.2)
    for k, (name, a, b) in enumerate((("A", "0.544", "14.75"), ("B", "0.381", "10.3"), ("C", "0.262", "3.38"))):
        x = 0.05 + 4.5 * k
        card(c, x, 0.1, x + 4.3, 5.4)
        zircon(c, x + 2.7, 4.3, 0.95, 0.15 * (k - 1))
        bold(c, x + 0.85, 4.3, f"grain {name}")
        words(c, x + 0.4, 2.55, "$^{206}$Pb$/^{238}$U", pos="right")
        words(c, x + 3.9, 2.55, a, pos="left")
        words(c, x + 0.4, 1.45, "$^{207}$Pb$/^{235}$U", pos="right")
        words(c, x + 3.9, 1.45, b, pos="left")
        c.segment((x + 0.4, 2.0), (x + 3.9, 2.0), color=PALE, width=0.9)


@figure("e4-07-a-rock-that-cools", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Temperature against time for one granite. Muscovite shut at 350 °C 289.4 million years ago, biotite at 280 °C 278 million years ago, and the feldspar microcline between 150 and 200 °C about 250 million years ago. A dashed line joins the three marks and falls to the right.")
def cools(c):
    """E4, Chapter 7, fig:wcl-cooling."""
    page(c, FULL, 3.1)
    p = Plot(c, (1.2, 1.1, 12.9, 7.1), (300, 240), (0, 400))
    for k in range(100, 401, 100):
        p.line((300, k), (240, k), color=PALE, width=0.4)
    p.axes((300, 290, 280, 270, 260, 250, 240), (0, 100, 200, 300, 400), "millions of years before today", "temperature in °C")
    p.points((289.4, 278, 250), (350, 280, 175), color=GREY, width=1.3, dash="dashed")
    for t, h in ((289.4, 350), (278, 280)):
        spot(c, p.at(t, h), ARGON, 0.11)
    c.segment(p.at(250, 150), p.at(250, 200), color=ARGON, width=4.0, layer=MARK)
    lines(c, p.at(288.2, 0)[0], p.at(0, 368)[1], ["muscovite, 289.4 Ma, 350 °C"])
    lines(c, p.at(276.8, 0)[0], p.at(0, 298)[1], ["biotite, 278 Ma, 280 °C"])
    lines(c, p.at(259, 0)[0], p.at(0, 262)[1], ["feldspar, about 250 Ma,", "150 to 200 °C"])
    words(c, *p.at(297, 60), "each mark: a door that shut and kept its argon", pos="right")


@figure("e4-07-check-which-clock-was-reset", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="A piece of an invented rock with a violet zircon, a dark needle of hornblende and a green flake of biotite. Beside it their ages: zircon 2700 million years on both clocks, hornblende by argon 2690, and biotite by argon 1800.")
def reset(c):
    """E4, Chapter 7, fig:wcl-check-reset."""
    page(c, FULL, 2.7)
    c.polygon(blob(2.75, 3.4, 2.45, 12, n=15, rough=0.06, flat=1.0), fill=tint(GREY, 0.82), color=GREY, width=1.4, layer=FILL)
    zircon(c, 2.6, 4.9, 0.62, 0.3, layer=MARK)
    c.polygon([(1.1, 2.6), (1.45, 2.45), (2.7, 3.75), (2.35, 3.9)], color=BLACK, fill=tint(BLACK, 0.4), width=1.2, layer=MARK)
    c.polygon([(3.1, 1.7), (4.3, 2.0), (4.45, 2.75), (3.35, 2.6)], color=ARGON, fill=tint(ARGON, 0.55), width=1.2, layer=MARK)
    for q, y, name, clock, age, color in (((3.2, 5.05), 5.7, "zircon", "uranium and lead, both clocks", "2700 Ma", LEAD), ((2.62, 3.72), 3.5, "hornblende", "potassium and argon", "2690 Ma", BLACK),
                                          ((4.4, 2.4), 1.3, "biotite", "potassium and argon", "1800 Ma", ARGON)):
        c.segment(q, (6.2, y), color=color, width=0.9, layer=MARK)
        bold(c, 6.4, y + 0.25, name, pos="right", color=color)
        words(c, 6.4, y - 0.27, clock, pos="right")
        bold(c, W - 0.2, y + 0.25, age, pos="left")


@figure("e4-07-eleven-thousand-halvings", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The part of carbon-14 that is left, on a scale in which each step down is a factor of ten, against 0 to 100,000 years. A straight line falls from 1 to about five millionths. A mark at 50,000 years stands near two thousandths. An arrow at the right edge points on to the dinosaurs, 75 metres away.")
def halvings(c):
    """E4, Chapter 7, fig:wcl-halvings."""
    page(c, FULL, 3.0)
    p = Plot(c, (1.3, 1.1, 12.7, 6.9), (0, 100000), (-6, 0))
    for k in range(-6, 1):
        p.line((0, k), (100000, k), color=PALE, width=0.5)
        c.text((1.14, p.at(0, k)[1]), ten(k), pos="left", gap=0, size="footnotesize", tick=True)
    p.axes((0, 20000, 40000, 60000, 80000, 100000), (), "years", "part of the carbon-14 that is left", fx=lambda v: f"{v:,.0f}" if v >= 10000 else f"{v:.0f}")
    f = lambda t: t / HALF["C"] * math.log10(0.5)  # noqa: E731
    assert abs(10 ** f(5e4) - 0.0023) < 1e-4 and abs(66e6 / 1e5 * 11.4 / 100 - 75) < 0.5
    p.line((0, 0), (100000, f(100000)), color=CARBON, width=2.2)
    spot(c, p.at(50000, f(50000)), CARBON, 0.11)
    words(c, p.at(52000, 0)[0], p.at(0, -2.4)[1], "50,000 years: about 2 in a thousand", pos="right")
    lines(c, 9.7, 5.9, ["to the dinosaurs,", "75 m from here"])
    way(c, (12.5, 5.05), (13.35, 5.05), color=BAD, width=2.2)


@figure("e4-07-error-the-glass-must-be-empty", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Left, crossed out in red: one hourglass with an empty lower half and the words only this one tells the time. Right: three hourglasses that began with the same dark sand below. Their necks are narrow, wider and widest, so that little, more and much new sand has fallen on it.")
def error(c):
    """E4, Chapter 7, fig:wcl-error-glass."""
    page(c, FULL, 3.1)
    card(c, 0.05, 0.1, 4.0, 7.75, color=BAD)
    glass(c, 2.0, 4.6, 1.15, 0.7, 0.0, run=False)
    cross(c, 2.0, 4.6, s=1.25)
    lines(c, 2.0, 1.75, ["``it works only when", "the glass was empty''"], step=0.5, pos="center")
    card(c, 4.25, 0.1, W - 0.05, 7.75, color=LEAF)
    for k, (neck, below, top) in enumerate(((0.05, 0.3, 0.62), (0.13, 0.42, 0.5), (0.24, 0.6, 0.32))):
        glass(c, 5.75 + 3.05 * k, 4.6, 1.15, top, below, old=0.2, neck=neck)
        words(c, 5.75 + 3.05 * k, 1.95, ("narrow neck", "wider neck", "widest neck")[k])
    words(c, 8.8, 7.3, "the same time, the same dark sand at the start")
    lines(c, 8.8, 1.2, ["Three glasses together tell how much lay there,", "and for how long they have been running."], step=0.5, pos="center")
