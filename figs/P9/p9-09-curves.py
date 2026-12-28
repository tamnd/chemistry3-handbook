"""P9, Chapter 9: the curves over the angle of one double bond, the boxes, the wait in the dark, the old rule and its limit."""

from _p9_ret import (
    BAD,
    BENT,
    DONE,
    FULL,
    GREY,
    HEAT,
    INK,
    STAR,
    Plot,
    box,
    crossing,
    figure,
    hue,
    lines,
    math,
    np,
    page,
    photon,
    tint,
    wavy,
    way,
    words,
)

COLOURS = "real"                         # light in its colours
ground, excited = crossing.ground, crossing.excited
low, high = np.vectorize(ground), np.vectorize(excited)
K = 119626.565638697
R, T, KBH = 8.314462618e-3, 298.15, 1.380649e-23 / 6.62607015e-34


def pair(c, frame, top=350, ticks=True, words_y="energy, kJ/mol", xlabel="angle of the double bond, degrees"):
    """The two curves of the model in a frame."""
    p = Plot(c, frame, (0, 180), (0, top))
    p.axes((0, 45, 90, 135, 180), (0, 100, 200, 300) if ticks else (), xlabel, words_y)
    p.curve(low, color=INK, width=1.8)
    p.curve(high, color=STAR, width=1.8)
    return p


@figure("p9-09-boxes-of-a-double-bond", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three columns with two boxes each. Flat and in the dark: two electrons in the low box, none in the high one. Flat after a photon: one electron in each. Turned by 90 degrees: the two boxes have met in the middle, with one electron each. Above the columns a double bond from the side, flat, flat and turned.")
def boxes(c):
    """P9, Chapter 9, fig:ret-boxes."""
    page(c, FULL, 2.6)
    for k, (x, name, angle) in enumerate(((2.3, "flat, in the dark", 0), (6.8, "flat, after a photon", 0), (11.3, "turned by 90°", 90))):
        words(c, x, 6.2, "\\textbf{" + name + "}")
        c.segment((x - 0.55, 5.2), (x + 0.55, 5.2), color=INK, width=2.4)
        for s in (-1, 1):
            tilt = 90 if s < 0 or angle == 0 else 25
            for e, shade in ((1, "#B45309"), (-1, "#1D4ED8")):
                t = math.radians(tilt)
                mx, my = x + s * 0.55 + e * 0.27 * math.cos(t), 5.2 + e * 0.27 * math.sin(t)
                pts = [(mx + 0.27 * math.cos(u) * math.cos(t) - 0.13 * math.sin(u) * math.sin(t), my + 0.27 * math.cos(u) * math.sin(t) + 0.13 * math.sin(u) * math.cos(t)) for u in np.linspace(0, 2 * math.pi, 40)]
                c.polygon(pts, fill=tint(shade, 0.6), color=shade, width=0.8)
        if angle == 0:
            box(c, x, 1.45, (1, -1) if k == 0 else (1,))
            box(c, x, 3.75, () if k == 0 else (-1,))
            words(c, x - 0.55, 1.45, "$\\pi$", pos="left")
            words(c, x - 0.55, 3.75, "$\\pi^*$", pos="left")
        else:
            box(c, x - 0.37, 2.6, (1,))
            box(c, x + 0.37, 2.6, (-1,))
        words(c, x, 0.5, ("holds the plane", "nothing holds the plane", "no wish to go back up")[k], color=(INK, STAR, STAR)[k])
    photon(c, (4.0, 1.6), (4.0, 3.6), 435, 2.0)
    words(c, 4.2, 2.6, "light", pos="right", color=hue(435))
    wavy(c, (8.6, 2.6), (9.9, 2.6), color=HEAT)
    words(c, 9.25, 3.0, "it turns")


@figure("p9-09-a-hinge-in-light", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two curves of energy over the angle from 0 to 180 degrees. The lower one begins at 50, has its top of 150 near 84 degrees and ends at 0. The upper one begins at 325, has its lowest point of 160 at 90 degrees and ends at 325. A straight arrow goes up at 0 degrees, a row of dots rolls down to 90 degrees, and from there two arrows go down on both sides of the lower curve.")
def hinge(c):
    """P9, Chapter 9, fig:ret-hinge."""
    page(c, FULL, 3.0)
    p = pair(c, (1.3, 1.35, 9.4, 6.9))
    q = [p.at(2, low(2)), p.at(2, high(2))]
    photon(c, q[0], q[1], K / 275, 2.2)
    p.text(5, 215, "light, 275", pos="right", color=hue(K / 275))
    for a in (14, 28, 42, 56, 70, 82):
        c.circle(p.at(a, high(a) + 9), 0.09, color=STAR, fill=tint(STAR, 0.5), width=0.9)
    p.text(36, 305, "2, 3: it rolls", pos="right", color=STAR)
    for a, b, color in ((92, 125, DONE), (76, 43, HEAT)):
        u = np.linspace(a, b, 40)
        up = [p.at(x, low(x) + 12) for x in u]
        c.path(up[:-4], color=color, width=1.5)
        c.arrow(up[-5], up[-1], color=color, width=1.5)
    p.text(130, 95, "straight", pos="right", color=DONE)
    p.text(33, 57, "back", color=HEAT)
    p.text(2, 27, "1", pos="right")
    lines(c, 9.9, 6.3, ["\\textbf{the excited molecule}", "a valley at 90°"], color=STAR)
    lines(c, 9.9, 4.55, ["\\textbf{gap at 90°}", f"{excited(90) - ground(90):.0f} kJ/mol"])
    lines(c, 9.9, 2.8, ["\\textbf{the ground state}", "a hill near 90°"])
    c.segment((9.8, 4.4), p.at(92, 155), color=GREY, width=0.7)


@figure("p9-09-barrier-in-the-dark", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A straight line that rises. To the right the height of the pass from 80 to 140 kJ/mol, upward the half-life at 25 degrees on a scale of powers of ten from seconds to ten thousand years. Azobenzene at 96 to 100 lies at hours, and two points for the dye of the eye lie at some hundred and some thousand years.")
def barrier(c):
    """P9, Chapter 9, fig:ret-barrier."""
    page(c, FULL, 2.7)

    def half(g):
        return math.log10(math.log(2) / (KBH * T * math.exp(-g / (R * T))))
    year = 3.156e7
    p = Plot(c, (2.2, 1.35, 9.6, 6.1), (80, 140), (0, 12))
    marks = ((0, "1 s"), (math.log10(3600), "1 hour"), (math.log10(86400), "1 day"), (math.log10(year), "1 year"), (math.log10(1000 * year), "1000 years"))
    p.axes((80, 90, 100, 110, 120, 130, 140), (), "height of the pass, kJ/mol", "")
    for v, name in marks:
        p.level(v, color="#E5E7EB", width=0.8, dash="solid")
        x0, y = p.at(80, v)
        words(c, x0 - 0.15, y, name, pos="left", size="footnotesize")
    words(c, 0.1, 6.4, "half-life at 25 °C", pos="right")
    p.curve(np.vectorize(half), color=INK, width=1.8)
    assert abs(half(100) - math.log10(3.7e4)) < 0.01 and abs((half(110) - half(100)) - 10 / 5.708) < 0.01
    p.dots([96, 100], [half(96), half(100)], r=2.2, color=BENT)
    lines(c, 9.9, 3.2, ["azobenzene, 96 and", "100: 2 and 10 hours"], color=BENT)
    c.segment((9.8, 2.95), p.at(101, half(100) - 0.1), color=GREY, width=0.7)
    # the dye of the eye: the half-lives are measured, at 37 and at 17 degrees; the pass belongs to these temperatures
    p.room(130, 137, STAR, 0.88)
    lines(c, 9.9, 5.8, ["the dye of the eye:", "130 to 137 for 420", "and 3700 years"], color=STAR)


@figure("p9-09-check-place-the-photon", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The two curves of the model with four arrows. A goes straight up at 0 degrees, B goes straight down at 66 degrees from the upper to the lower curve, C runs along the lower curve over its hill, and D goes slanted from the bent form to the upper curve at 47 degrees.")
def place(c):
    """P9, Chapter 9, fig:ret-check-place."""
    page(c, FULL, 2.7)
    p = pair(c, (1.6, 1.35, 12.6, 6.1))
    c.arrow(p.at(1.5, 50), p.at(1.5, high(1.5)), color=INK, width=1.7)
    p.text(4, 180, "\\textbf{A}", pos="right")
    c.arrow(p.at(66, high(66)), p.at(66, low(66)), color=INK, width=1.7)
    p.text(69, 157, "\\textbf{B}", pos="right")
    pts = [p.at(x, low(x) - 14) for x in np.linspace(48, 118, 60)]
    c.path(pts[:-5], color=INK, width=1.7)
    c.arrow(pts[-6], pts[-1], color=INK, width=1.7)
    p.text(84, 112, "\\textbf{C}")
    c.arrow(p.at(4, 55), p.at(47, high(47)), color=INK, width=1.7)
    p.text(34, 158, "\\textbf{D}", pos="right")


@figure("p9-09-where-the-old-rule-fails", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A curve that falls from left to right. To the right the gap between two states from 0 to 300 kJ/mol, upward the time h divided by the gap in femtoseconds. A grey stripe from 10 to 30 fs marks a swing of a bond. At 11 kJ/mol the time is 36 fs, at 275 it is 1.5 fs.")
def rule(c):
    """P9, Chapter 9, fig:ret-old-rule."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.3, 1.35, 9.6, 5.9), (0, 300), (0, 50))
    x0, y0 = p.at(0, 10)
    x1, y1 = p.at(300, 30)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(HEAT, 0.8), color=None, layer=0)
    p.axes((0, 50, 100, 150, 200, 250, 300), (0, 10, 20, 30, 40, 50), "gap to the next state, kJ/mol", "$h/\\Delta E$, fs")

    def time(e):
        return 6.62607015e-34 * 6.02214076e23 / (np.asarray(e) * 1e3) * 1e15
    p.curve(time, 8.0, 300, STAR, 1.8)
    p.dots([11, 275], [time(11), time(275)], r=2.2, color=INK)
    assert abs(time(11) - 36.3) < 0.1 and abs(time(275) - 1.45) < 0.01
    p.show("at 90° in the model: 36 fs", (52, 41), 13, 36.5, pos="right")
    p.show("at the start: 1.5 fs", (235, 7), 272, 2.0, pos="left")
    p.text(190, 20, "one swing of a bond")
    lines(c, 10.0, 4.7, ["\\textbf{left:} the electrons", "come too late"], color=STAR)
    lines(c, 10.0, 2.4, ["\\textbf{right:} the electrons", "follow easily"])


@figure("p9-09-error-light-pushes-over", size=(FULL, 2.5), aspect="auto", kind="energy-profile",
        alt="Left, crossed out: a photon throws a ball from the left valley over the hill of the lower curve. Right, with a tick: the photon goes up to the upper curve, the ball rolls down to 90 degrees and comes down on one of two sides.")
def error(c):
    """P9, Chapter 9, fig:ret-push-over."""
    page(c, FULL, 2.5)
    for x, right in ((0.5, False), (7.4, True)):
        p = Plot(c, (x, 1.0, x + 5.6, 5.3), (0, 180), (0, 350))
        p.axes(xlabel="angle", ylabel="energy")
        p.curve(low, color=INK, width=1.8)
        if right:
            p.curve(high, color=STAR, width=1.8)
            photon(c, p.at(3, 52), p.at(3, high(3)), 435, 2.0)
            for a in (16, 32, 48, 64, 80):
                c.circle(p.at(a, high(a) + 11), 0.09, color=STAR, fill=tint(STAR, 0.5), width=0.9)
            way(c, p.at(96, 158), p.at(124, low(124) + 14), color=DONE, width=1.6)
            way(c, p.at(72, 156), p.at(46, low(46) + 14), color=HEAT, width=1.6)
            words(c, x + 2.8, 5.75, "\\textbf{Light changes the curve}", color=DONE)
        else:
            t = np.linspace(0, 1, 50)
            pts = [p.at(8 + 150 * s, 60 + 610 * s * (1 - s)) for s in t]
            c.path(pts[:-4], color=BAD, width=1.6, dash="dashed")
            c.arrow(pts[-5], pts[-1], color=BAD, width=1.6)
            c.circle(p.at(4, 62), 0.13, color=INK, fill=tint(HEAT, 0.5), width=1.0)
            photon(c, (x + 0.12, 3.6), p.at(4, 78), 435, 2.0)
            words(c, x + 2.8, 5.75, "\\textbf{Light throws it over}", color=BAD)
            c.segment((x + 0.3, 1.2), (x + 5.4, 5.2), color=BAD, width=1.3)
            c.segment((x + 0.3, 5.2), (x + 5.4, 1.2), color=BAD, width=1.3)


@figure("p9-09-problem-two-curves", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two curves over the angle. The lower one has a hill near 90 degrees. The upper one falls from the left into a small dip near 25 degrees, then has a small bump near 45 degrees, and then falls to its lowest point at 90 degrees.")
def bump(c):
    """P9, Chapter 9, fig:ret-problem-curves."""
    page(c, FULL, 2.5)
    p = Plot(c, (1.6, 1.35, 9.6, 5.7), (0, 180), (0, 350))

    def up(a):
        return high(a) + 62 * np.exp(-((a - 46) / 13) ** 2) + 62 * np.exp(-((a - 134) / 13) ** 2)
    v = up(np.linspace(0, 90, 901))
    first = int(np.argmax(np.diff(v) > 0))
    top = first + int(np.argmax(np.diff(v)[first:] < 0))
    assert 200 < first < 380 and v[top] - v[first] > 4
    p.axes((0, 45, 90, 135, 180), (0, 100, 200, 300), "angle of the double bond, degrees", "energy, kJ/mol")
    p.curve(low, color=INK, width=1.8)
    p.curve(up, color=STAR, width=1.8)
    c.arrow(p.at(1.5, 52), p.at(1.5, up(1.5)), color=hue(435), width=1.9)
    p.show("a dip and a bump", (60, 322), 44, up(44) + 4, pos="right")
    lines(c, 10.0, 4.9, ["\\textbf{above:} the excited", "molecule"], color=STAR)
    lines(c, 10.0, 2.6, ["\\textbf{below:} the ground", "state"])
