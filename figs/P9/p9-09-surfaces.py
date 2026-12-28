"""P9, Chapter 9: two surfaces that touch, the way through the funnel, and the crossing of two lines with a coupling."""

from _p9_ret import (
    BENT,
    DONE,
    FULL,
    GREY,
    HEAT,
    INK,
    STAR,
    STRAIGHT,
    Cones,
    Plot,
    card,
    crossing,
    figure,
    hue,
    lines,
    np,
    page,
    photon,
    star,
    stream,
    tint,
    way,
    words,
)

COLOURS = "real"                         # light in its colours
SLOPE = crossing.SLOPES / 2              # one line goes up and one goes down, kJ/mol for each angstrom


def apart(h, sign, slope=SLOPE):
    """One of the two curves that come out when two lines mix."""
    return lambda x: sign * np.sqrt((slope * np.asarray(x)) ** 2 + h * h)


@figure("p9-09-funnel-between-surfaces", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Left, two cones tip to tip, an orange one above and a dark one below. Two lines on them mark two cuts, one through the tips and one beside them. Right, the two cuts as graphs: through the tip two lines cross, beside the tip two curves come near and leave a gap.")
def funnel(c):
    """P9, Chapter 9, fig:ret-conical-intersection. E = +-sqrt((a x)^2 + (b y)^2) with a = b = 1."""
    page(c, FULL, 2.9)
    k = Cones(3.6, 3.65, 2.6, 2.35)
    k.draw(c)
    for sign in (-1, 1):
        k.line(c, 0.0, DONE, 2.0, sign)
        k.line(c, -0.45, BENT, 2.0, sign)
    words(c, 0.2, 6.9, "energy", pos="right")
    words(c, 6.9, 6.2, "\\textbf{excited}", color=STAR)
    words(c, 6.9, 1.0, "\\textbf{ground}")
    for x, y0, name, h, color in ((8.6, 4.35, "through the tip", 0.0, DONE), (8.6, 0.75, "beside the tip", 0.45, BENT)):
        p = Plot(c, (x, y0, x + 4.4, y0 + 2.4), (-1, 1), (-1.1, 1.1))
        for sign, tone in ((1, STAR), (-1, INK)):
            p.curve(apart(h, sign, 1.0), color=tone, width=1.8)
        words(c, x + 2.2, y0 + 2.65, "\\textbf{" + name + "}", color=color)
        words(c, x + 2.2, y0 - 0.25, "no gap" if h == 0 else "a gap stays", color=GREY)


@figure("p9-09-check-touch-or-avoid", size=(FULL, 2.2), aspect="auto", kind="energy-profile",
        alt="Three small graphs of two curves each. A: the curves meet in a point. B: they come near and leave a small gap. C: a large gap stays between them.")
def touch(c):
    """P9, Chapter 9, fig:ret-gap-beside."""
    page(c, FULL, 2.2)
    for k, (name, h) in enumerate((("A", 0.0), ("B", 0.1), ("C", 0.75))):
        x = 0.7 + 4.45 * k
        p = Plot(c, (x, 0.95, x + 3.5, 4.6), (-1, 1), (-1.3, 1.3))
        p.axes(xlabel="shape", ylabel="energy" if k == 0 else "")
        for sign, tone in ((1, STAR), (-1, INK)):
            p.curve(apart(h, sign, 1.0), color=tone, width=1.8)
        words(c, x + 1.75, 5.1, f"\\textbf{{{name}}}")


@figure("p9-09-ball-through-the-funnel", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Four small pictures of the same two curves. One: a straight arrow lifts a ball to the upper curve. Two: the ball rolls down the upper curve. Three: it stands in the narrow place between the curves. Four: on the lower curve 65 of 100 have gone to the right and 35 to the left.")
def ball(c):
    """P9, Chapter 9, fig:ret-ball."""
    page(c, FULL, 2.6)
    low, high = np.vectorize(crossing.ground), np.vectorize(crossing.excited)
    for k, name in enumerate(("light", "slope", "funnel", "two valleys")):
        x = 0.25 + 3.4 * k
        p = Plot(c, (x, 1.4, x + 2.95, 5.4), (-6, 186), (-15, 360))
        p.curve(high, 0, 180, STAR, 1.6)
        p.curve(low, 0, 180, INK, 1.6)
        words(c, x + 1.47, 5.95, f"\\textbf{{{k + 1}}}  {name}")
        if k == 0:
            photon(c, p.at(3, 68), p.at(3, high(3) - 4), 435, 1.9)
            c.circle(p.at(4, 66), 0.13, color=INK, fill=tint(HEAT, 0.6), width=0.9)
            star(c, *p.at(6, 348))
        elif k == 1:
            c.circle(p.at(48, high(48) + 15), 0.13, color=STAR, fill=tint(STAR, 0.5), width=0.9)
            way(c, p.at(56, high(56) + 20), p.at(80, high(80) + 16), color=STAR, width=1.5)
        elif k == 2:
            c.circle(p.at(90, 158), 0.16, color=STAR, fill=tint(STAR, 0.5), width=0.9)
        else:
            c.circle(p.at(4, 66), 0.13, color=HEAT, fill=tint(HEAT, 0.5), width=0.9)
            c.circle(p.at(173, 16), 0.13, color=DONE, fill=tint(DONE, 0.5), width=0.9)
            way(c, p.at(98, 158), p.at(134, low(134) + 18), color=DONE, width=2.4)
            way(c, p.at(76, 158), p.at(40, low(40) + 18), color=HEAT, width=1.3)
            p.text(24, 8, "\\textbf{35}", color=HEAT)
            p.text(140, 8, "\\textbf{65}", color=DONE)
    words(c, 6.8, 0.65, "energy upward, the angle of the bond to the right: 0° bent, 180° straight", color=GREY)


@figure("p9-09-crossing-in-one-dimension", size=(FULL, 2.8), aspect="auto", kind="energy-profile",
        alt="Two broken lines cross at zero, one rising and one falling. Two solid curves follow them and bend away from each other in the middle with a gap of 4 kJ/mol. The way to the right is from minus 0.1 to 0.1 angstroms, the energy from minus 10 to 10 kJ/mol.")
def cross(c):
    """P9, Chapter 9, fig:ret-crossing. Slopes +100 and -100 kJ/mol for each angstrom, coupling 2."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.4, 1.35, 8.9, 6.3), (-0.1, 0.1), (-11, 11))
    p.axes((-0.1, -0.05, 0, 0.05, 0.1), (-10, -5, 0, 5, 10), "way along the shape, Å", "energy, kJ/mol")
    for s, color in ((1, BENT), (-1, STRAIGHT)):
        p.curve(lambda x, s=s: s * SLOPE * np.asarray(x), color=color, width=1.5, dash="dashed")
    p.curve(apart(2, 1), color=STAR, width=1.9)
    p.curve(apart(2, -1), color=INK, width=1.9)
    c.arrow(p.at(0, 0), p.at(0, 1.95), color=GREY, width=0.9)
    c.arrow(p.at(0, 0), p.at(0, -1.95), color=GREY, width=0.9)
    lines(c, 9.3, 5.9, ["\\textbf{broken lines:}", "the two characters"])
    lines(c, 9.3, 4.65, ["\\textbf{upper curve}"], color=STAR)
    c.segment((9.2, 3.83), p.at(0.004, 0.2), color=GREY, width=0.7)
    lines(c, 9.3, 3.83, ["gap $2H_{12}$: 4 kJ/mol"], color=GREY)
    lines(c, 9.3, 2.95, ["\\textbf{lower curve}"])


@figure("p9-09-chance-against-coupling", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A curve that begins at 1 for a coupling of zero, falls slowly at first and then faster, reaches one half at 3.7 kJ/mol and is near zero at 10. Dots at 0.5, 1, 2, 5 and 10 kJ/mol with 0.99, 0.95, 0.82, 0.29 and 0.01.")
def chance(c):
    """P9, Chapter 9, fig:ret-chance."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.4, 1.35, 9.6, 5.8), (0, 10), (0, 1))
    p.axes((0, 2, 4, 6, 8, 10), (0, 0.2, 0.4, 0.6, 0.8, 1), "coupling $H_{12}$, kJ/mol", "chance to keep the character")
    half = next(h for h in np.arange(3, 5, 0.001) if crossing.keep(h, 1000) <= 0.5)
    assert abs(half - 3.74) < 0.01
    p.level(0.5, 0, half, GREY, 0.9)
    p.upright(half, 0, 0.5, GREY, 0.9)
    p.curve(np.vectorize(lambda h: crossing.keep(h, 1000)), color=STAR, width=1.9)
    five = (0.5, 1, 2, 5, 10)
    p.dots(five, [crossing.keep(h, 1000) for h in five], r=2.3, color=INK)
    lines(c, 10.0, 5.2, ["\\textbf{weak coupling:}", "straight on, and", "the curve changes"], color=STAR)
    lines(c, 10.0, 3.0, ["\\textbf{strong coupling:}", "along the curve,", "the character", "changes"])


@figure("p9-09-faster-is-straighter", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Four pictures, one for each speed. A stream of 100 comes from the left and parts in two. The part that goes straight on up is 8, 29, 54 and 73 for 500, 1000, 2000 and 4000 metres per second. The other part bends down and is 92, 71, 46 and 27.")
def faster(c):
    """P9, Chapter 9, fig:ret-faster. Coupling 5 kJ/mol. The widths are the shares."""
    page(c, FULL, 2.9)
    unit = 1.3
    for k, v in enumerate((500, 1000, 2000, 4000)):
        x = 0.2 + 3.4 * k
        go = crossing.keep(5, v)
        assert round(100 * go) == (8, 29, 54, 73)[k]
        t = np.linspace(0, 1, 40)

        def band(y0, y1, w, color, x=x, t=t):
            s = 3 * t ** 2 - 2 * t ** 3
            top = [(x + 0.7 + 1.5 * u, y0 + w / 2 + (y1 - y0) * q) for u, q in zip(t, s, strict=True)]
            low = [(a, b - w) for a, b in reversed(top)]
            c.polygon([*top, (x + 2.2, y1 + w / 2 + 0.12), (x + 2.6, y1), (x + 2.2, y1 - w / 2 - 0.12), *low], fill=tint(color, 0.5), color=color, width=0.8)
        a, b = unit * go, unit * (1 - go)
        c.polygon([(x, 3.8 - unit / 2), (x + 0.7, 3.8 - unit / 2), (x + 0.7, 3.8 + unit / 2), (x, 3.8 + unit / 2)], fill=tint(GREY, 0.6), color=GREY, width=0.8)
        band(3.8 + unit / 2 - a / 2, 5.45, a, STAR)
        band(3.8 - unit / 2 + b / 2, 2.15, b, INK)
        words(c, x + 1.0, 5.75, f"\\textbf{{{100 * go:.0f}}}", color=STAR)
        words(c, x + 1.0, 1.85, f"\\textbf{{{100 - round(100 * go)}}}")
        words(c, x + 1.3, 6.9, f"\\textbf{{{v} m/s}}")
    words(c, 3.4, 0.55, "\\textbf{up:} straight on, keeps the character", color=STAR)
    words(c, 10.2, 0.55, "\\textbf{down:} stays on its curve")


@figure("p9-09-check-more-coupling", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Two graphs with the same two broken lines that cross. In A the solid curves leave a gap of 4 kJ/mol in the middle, in B the gap is 10 kJ/mol.")
def more(c):
    """P9, Chapter 9, fig:ret-check-coupling."""
    page(c, FULL, 2.6)
    for x, name, h in ((1.2, "A", 2), (8.0, "B", 5)):
        p = Plot(c, (x, 1.35, x + 5.2, 5.5), (-0.1, 0.1), (-12, 12))
        p.axes((-0.1, 0, 0.1), (-10, -5, 0, 5, 10), "way along the shape, Å", "energy, kJ/mol")
        for s in (1, -1):
            p.curve(lambda q, s=s: s * SLOPE * np.asarray(q), color=GREY, width=1.2, dash="dashed")
        p.curve(apart(h, 1), color=STAR, width=1.9)
        p.curve(apart(h, -1), color=INK, width=1.9)
        words(c, x + 3.9, 6.0, f"\\textbf{{{name}}}")


@figure("p9-09-summary-hinge-and-funnel", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Five cards in a row. Light: the colour and the coefficient decide. Slope: the shape of the upper curve. Funnel: a place where two surfaces touch. Two sides: speed and coupling. A mixture at rest: four numbers and the colour.")
def summary(c):
    """P9, Chapter 9, fig:ret-summary."""
    page(c, FULL, 2.4)
    low, high = np.vectorize(crossing.ground), np.vectorize(crossing.excited)
    names = ("light", "slope", "funnel", "two sides", "a mixture")
    under = (("the colour", "and $\\varepsilon$"), ("the upper", "curve"), ("where two", "surfaces touch"), ("speed and", "coupling"), ("four numbers,", "not the lamp"))
    for k in range(5):
        x = 0.15 + 2.7 * k
        card(c, x, 1.55, x + 2.45, 5.0, color=GREY)
        words(c, x + 1.22, 5.45, f"\\textbf{{{names[k]}}}", color=(hue(435), STAR, STAR, DONE, INK)[k])
        for j, s in enumerate(under[k]):
            words(c, x + 1.22, 1.05 - 0.46 * j, s)
        if k < 4:
            p = Plot(c, (x + 0.2, 1.8, x + 2.25, 4.75), (0, 180), (-10, 345))
            p.curve(high, color=STAR, width=1.3)
            p.curve(low, color=INK, width=1.3)
            if k == 0:
                photon(c, p.at(4, 55), p.at(4, high(4)), 435, 1.8)
            elif k == 1:
                way(c, p.at(30, high(30) + 22), p.at(74, high(74) + 20), color=STAR, width=1.5)
            elif k == 2:
                c.circle(p.at(90, 156), 0.17, color=STAR, fill=tint(STAR, 0.4), width=1.0)
            else:
                way(c, p.at(100, 157), p.at(142, low(142) + 18), color=DONE, width=2.0)
                way(c, p.at(74, 157), p.at(30, low(30) + 18), color=HEAT, width=1.2)
        else:
            stream(c, x + 0.45, x + 2.0, 3.85, 0.34, STRAIGHT)
            stream(c, x + 2.0, x + 0.45, 2.85, 0.34, BENT)
