"""P9, Chapter 6: pairs in the dark against collisions, the clock, the warmth, both ways at once."""

from _p9_qch import (
    DONE,
    FULL,
    GLOW,
    GREY,
    INK,
    PALE,
    PART,
    STAR,
    WARM,
    WIDE,
    Plot,
    ball,
    bold,
    card,
    figure,
    np,
    page,
    part,
    ring,
    rows,
    tint,
    words,
)

COLOURS = "real"


@figure("p9-06-pairs-before-the-light", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="Two fields with eight molecules each before the light comes. Left, collisions: all eight molecules are free, and small red squares with arrows swim between them. Right, pairs: four of the eight molecules have a red square stuck to them and stand dark in a frame, the other four are free, and no square moves.")
def pairs(c):
    """P9, Chapter 6, fig:qch-pairs."""
    page(c, FULL, 3.0)
    spots = ((0.9, 1.6), (2.6, 1.5), (4.4, 1.7), (5.6, 2.9), (1.2, 3.3), (3.2, 3.2), (2.2, 4.8), (4.7, 4.6))
    for n, name in enumerate(("collisions", "pairs in the dark")):
        x = 0.1 + 6.75 * n
        card(c, x, 0.1, x + 6.5, 7.5)
        words(c, x + 3.25, 7.0, bold(name))
        words(c, x + 3.25, 6.45, "before the light comes", color=GREY)
        for k, (u, v) in enumerate(spots):
            stuck = n == 1 and k in (1, 3, 4, 7)
            ball(c, x + u, v, 0.3)
            if stuck:
                part(c, x + u + 0.43, v, 0.14)
                c.rounded_rect(x + u - 0.42, v - 0.42, x + u + 0.68, v + 0.42, 0.12, color=INK, width=1.0)
        if n == 0:
            for u, v, a, b in ((1.7, 2.2, 0.5, 0.35), (3.6, 2.2, -0.3, 0.5), (4.0, 3.9, 0.5, -0.35), (1.6, 4.1, -0.45, 0.35)):
                part(c, x + u, v, 0.14)
                c.arrow((x + u + 0.4 * a, v + 0.4 * b), (x + u + 1.5 * a, v + 1.5 * b), color=PART, width=1.1)
        words(c, x + 3.25, 0.55, "all can shine, each has less time" if n == 0 else "four are lost, four are not disturbed")


def counts():
    """The invented photons of the data folder: the middle of each box, alone, pairs, collisions."""
    r = rows("quench-model", "extract", "decays.csv")
    return [np.array([(float(q["from_ns"]) + float(q["to_ns"])) / 2 for q in r])] + [np.array([float(q[k]) for q in r]) for k in ("alone", "glass_a", "glass_b")]


@figure("p9-06-same-glow-other-clock", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two plots of photons counted in boxes of 2 nanoseconds. In both a grey curve for the dye without a partner falls from 725 with 10 nanoseconds. Left, pairs: blue rings begin near 360 and fall with 10 nanoseconds. Right, collisions: blue rings begin near 650 and fall with 5 nanoseconds. The number of photons under the blue curves is about 2000 in both.")
def clock(c):
    """P9, Chapter 6, fig:qch-other-clock. Rings: data/P9/quench-model. Curves: the model with 4000 or 2000 photons."""
    page(c, FULL, 3.0)
    t, alone, a, b = counts()
    assert 1900 < a.sum() < 2100 and 1900 < b.sum() < 2100
    for x0, name, y, n, tau in ((1.0, "pairs", a, 2000, 10), (8.1, "collisions", b, 2000, 5)):
        p = Plot(c, (x0, 1.25, x0 + 5.2, 6.2), (0, 40), (0, 800))
        p.axes((0, 10, 20, 30, 40), (0, 200, 400, 600, 800), "time after the flash, ns", "photons in 2 ns")
        p.curve(lambda u: 4000 * 0.2 * np.exp(-u / 10), color=GREY, width=1.2)
        p.dots(t, alone, r=1.2, color=GREY, hollow=True)
        p.curve(lambda u, n=n, tau=tau: n * 2 / tau * np.exp(-u / tau), color=GLOW, width=1.5)
        for u, v in zip(t, y, strict=True):
            ring(c, *p.at(u, v), color=GLOW, r=0.09)
        p.text(39, 740, bold(name), pos="left")
        p.text(39, 610, "with partner", pos="left", color=GLOW)
        p.text(39, 510, f"$\\tau$ = {tau} ns", pos="left", color=GLOW)
        p.text(39, 390, "without, 10 ns", pos="left", color=GREY)


@figure("p9-06-warm-tells-too", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two sketches of the old glow divided by the new one against the partner. Left, collisions: the warm line is steeper than the cold one. Right, pairs: the warm line is flatter than the cold one.")
def warm(c):
    """P9, Chapter 6, fig:qch-warm. A sketch: the slopes are chosen."""
    page(c, FULL, 2.5)
    for x0, name, cold, hot in ((0.8, "collisions", 1.0, 2.0), (7.9, "pairs", 2.0, 1.0)):
        p = Plot(c, (x0, 0.8, x0 + 3.9, 5.2), (0, 1), (0, 3.3))
        p.axes((), (1,), "partner", "$F_0/F$")
        for k, s, hue in ((cold, "cold", GLOW), (hot, "warm", WARM)):
            p.curve(lambda u, k=k: 1 + k * u, color=hue, width=1.8)
            words(c, x0 + 4.05, p.at(0, 1 + k)[1], s, pos="right", color=hue)
        words(c, x0 + 1.9, 5.5, bold(name), pos="right")


@figure("p9-06-curve-from-two-ways", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Against the partner from 0 to 50 millimoles in a litre the old glow divided by the new one bends upwards from 1 through 2.4 at 10 to 12 at 50. Below it a straight line for the lifetimes rises from 1 through 2 to 6. A bracket names the gap as the work of the pairs.")
def curve(c):
    """P9, Chapter 6, fig:qch-curve. A model with 100 and 20 L/mol."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.3, 1.25, 9.6, 6.4), (0, 52), (0, 13))
    p.axes((0, 10, 20, 30, 40, 50), (0, 2, 4, 6, 8, 10, 12), "partner, mmol/L", "ratio")

    def both(u):
        return (1 + 0.1 * u) * (1 + 0.02 * u)

    assert abs(both(10) - 2.4) < 1e-9 and abs(both(50) - 12) < 1e-9
    p.curve(both, color=PART, width=1.8)
    p.curve(lambda u: 1 + 0.1 * u, color=STAR, width=1.8)
    for u in (10, 50):
        ring(c, *p.at(u, both(u)), color=PART)
        ring(c, *p.at(u, 1 + 0.1 * u), color=STAR)
    c.arrow(p.at(40, 5.3), p.at(40, both(40) - 0.25), color=GREY, width=1.2)
    p.text(39, 6.4, "pairs", pos="left", color=GREY)
    words(c, 9.8, p.at(0, 12)[1], "brightness, $F_0/F$", pos="right", color=PART)
    words(c, 9.8, p.at(0, 6)[1], "lifetime, $\\tau_0/\\tau$", pos="right", color=STAR)
    p.text(4, 11.5, "model", color=GREY, pos="right")


@figure("p9-06-error-dimmer-means-fewer", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two rows of eight street lamps with a time line below each lamp. In the upper row four lamps are dark and four have a long yellow bar on their time line. In the lower row all eight lamps shine and each has a yellow bar of half the length.")
def lamps(c):
    """P9, Chapter 6, fig:qch-lamps. The sum of the lengths of the bars is the same in both rows."""
    page(c, FULL, 2.5)
    gold = "#CA8A04"
    for n, (y, name) in enumerate(((3.6, "half of the lamps are out"), (0.4, "each flash is half as long"))):
        words(c, 0.1, y + 2.35, bold(name), pos="right")
        words(c, WIDE - 0.1, y + 2.35, "bars: how long each lamp shines", pos="left", color=GREY)
        for k in range(8):
            x = 0.9 + 1.63 * k
            on = n == 1 or k % 2 == 0
            c.segment((x, y + 0.45), (x, y + 1.35), color=INK, width=1.6)
            c.circle((x, y + 1.6), 0.25, color=INK, width=1.1, fill=tint(gold, 0.35) if on else "white")
            long = 1.2 * (1 if n == 0 else 0.5) if on else 0
            c.segment((x - 0.6, y + 0.15), (x + 0.6, y + 0.15), color=PALE, width=5.0)
            if long:
                c.segment((x - 0.6, y + 0.15), (x - 0.6 + long, y + 0.15), color=gold, width=5.0)


@figure("p9-06-decision-in-three-questions", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Three cards with questions one below the other, each with answers to the right. One, is the plot of the glow a line? A line: one way, collisions or pairs. Upwards: probably both. Downwards: a part cannot be reached. Two, does the lifetime fall in step with the glow? Yes: collisions. It stays: pairs. It falls less: both. Three, what does warmth do to the slope? Steeper: speaks for collisions. Flatter: speaks for pairs.")
def decide(c):
    """P9, Chapter 6, fig:qch-decision."""
    page(c, FULL, 3.2)
    for k, (head, sub, answers) in enumerate(((("1. The shape", "is the plot of $F_0/F$ a line?"), None, (("a line", "one way, but which?"), ("bends up", "often both ways"), ("bends down", "a part is out of reach"))),
                                              (("2. The clock", "does $\\tau$ fall like the glow?"), DONE, (("it falls as much", "collisions"), ("it stays", "pairs"), ("it falls less", "both ways"))),
                                              (("3. The warmth", "what happens to the slope?"), None, (("steeper", "speaks for collisions"), ("flatter", "speaks for pairs"))))):
        y = 6.95 - 2.65 * k
        card(c, 0.1, y - 1.15, 5.3, y + 1.0, color=sub or INK, width=1.8 if sub else 0.9, fill=tint(DONE, 0.92) if sub else "white")
        words(c, 0.4, y + 0.4, bold(head[0]), pos="right", color=sub or INK)
        words(c, 0.4, y - 0.15, head[1], pos="right")
        if sub:
            words(c, 0.4, y - 0.72, "the judge", pos="right", color=DONE)
        for j, (a, b) in enumerate(answers):
            v = y + 0.62 * ((len(answers) - 1) / 2 - j)
            c.arrow((5.5, v), (6.1, v), color=GREY, width=1.1)
            words(c, 6.25, v, a + ":", pos="right")
            words(c, 9.25, v, b, pos="right", color=PART)


@figure("p9-06-check-collision-or-pair", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two plots against the partner from 0 to 20 millimoles in a litre. Left the filled squares of the brightness and the open rings of the lifetime both rise along one line from 1 to 1.6 at 20. Right the squares rise from 1 to 3 at 20, and the rings stay at 1.")
def which(c):
    """P9, Chapter 6, fig:qch-check-pair. Invented: collisions with 30 L/mol, pairs with 100 L/mol."""
    page(c, FULL, 2.7)
    for x0, name, kd, ks in ((1.0, "dye C", 0.03, 0), (8.1, "dye D", 0, 0.1)):
        p = Plot(c, (x0, 1.25, x0 + 5.2, 5.8), (0, 21), (0, 3.4))
        p.axes((0, 5, 10, 15, 20), (0, 1, 2, 3), "partner, mmol/L", "ratio")
        for v in (1, 2, 3):
            p.level(v, color=PALE, width=0.6, dash="solid")
        for u in (0, 5, 10, 15, 20):
            part(c, *p.at(u, (1 + kd * u) * (1 + ks * u)), 0.12)
            c.circle(p.at(u, 1 + kd * u), 0.2, fill=None, color=STAR, width=1.5)
        p.text(1, 3.15, bold(name), pos="right")
