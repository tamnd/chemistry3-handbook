"""T2, Chapter 2, the pictures of the opening and of the first section: the spoons, the plates and the numbers."""

from _t2 import says
from _t2_02 import (AMBER, BACK, BLUE, FULL, GREEN, GREY, MOMENTUM, SYRUP_60, SYRUP_T, dot, flux, gap, graph, hatch, math, page, rect, ten,
                    tint, water_table, words)

from chb.figlib import figure


def spoon(c, x, y, colour=GREY):
    """A spoon that hangs with its bowl down, from the side. (x, y) is the tip of the bowl."""
    c.segment((x, y + 0.9), (x, y + 2.0), color=colour, width=2.6)
    c.path([(x + 0.30 * math.sin(math.pi * k / 40), y + 0.45 - 0.45 * math.cos(math.pi * k / 40)) for k in range(81)], closed=True, color=colour,
           width=1.2, fill=tint(colour, 0.8))


def drop(c, x, y, r, colour):
    pts = [(x + r * math.sin(a) * (1 - 0.0 * a), y - r * math.cos(a)) for a in [math.pi * (0.8 * k / 20) for k in range(-20, 21)]]
    c.path([*pts, (x, y + 2.1 * r)], closed=True, color=colour, width=0.7, fill=tint(colour, 0.45))


@figure("t2-02-opening-two-spoons", size=(FULL, 3.3), kind="drawing",
        alt="Two rows of five spoons at five moments. The spoon out of water has a thin jet at the start, one drop after a second, and is "
            "nearly bare after that. The spoon out of syrup has a thread, a thinner thread, and drops, and it still shines after ten minutes.")
def spoons(c):
    page(c, FULL, 3.3)
    at = lambda k: 2.6 + 2.35 * k                                       # noqa: E731
    for k, t in enumerate(("at once", "1 s", "10 s", "1 min", "10 min")):
        words(c, at(k), 7.95, t)
    for y, name, col in ((5.3, "water", BLUE), (1.35, "syrup", AMBER)):
        words(c, 0.35, y + 0.6, name, pos="right", colour=col)
        for k in range(5):
            x = at(k)
            spoon(c, x, y)
            film = {"water": (0.10, 0.03, 0.02, 0, 0), "syrup": (0.20, 0.15, 0.10, 0.07, 0.04)}[name][k]
            if film:
                c.path([(x + (0.30 + film) * math.sin(math.pi * j / 40), y + 0.45 - (0.45 + film) * math.cos(math.pi * j / 40)) for j in range(81)],
                       closed=True, color=col, width=0.6, fill=tint(col, 0.55), layer=BACK)
    # what leaves
    c.path([(2.52, 5.2), (2.56, 4.2), (2.64, 4.2), (2.68, 5.2)], closed=True, color=BLUE, width=0.6, fill=tint(BLUE, 0.5))
    drop(c, at(1), 4.75, 0.09, BLUE)
    c.path([(2.40, 1.2), (2.54, 0.7), (2.54, 0.2), (2.66, 0.2), (2.66, 0.7), (2.80, 1.2)], closed=True, color=AMBER, width=0.6, fill=tint(AMBER, 0.5))
    c.path([(at(1) - 0.12, 1.22), (at(1) - 0.03, 0.8), (at(1) - 0.03, 0.2), (at(1) + 0.03, 0.2), (at(1) + 0.03, 0.8), (at(1) + 0.12, 1.22)], closed=True,
           color=AMBER, width=0.6, fill=tint(AMBER, 0.5))
    drop(c, at(2), 0.75, 0.13, AMBER)
    drop(c, at(3), 1.12, 0.08, AMBER)
    says(c, 13.2, 0.35, "invented times")


@figure("t2-02-three-views-viscosity", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a thread of syrup under a spoon. What the molecules do: layers beside the metal, slow at the "
            "metal and fast outside, with molecules that change over. What the curve says: the speed is zero at the metal and grows "
            "outwards, level at the free face.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.2, "what you see"), (6.75, "what the molecules do"), (11.2, "what the curve says")):
        words(c, x, 7.0, name)
    c.segment((2.2, 5.0), (2.2, 6.4), color=GREY, width=4)
    c.path([(2.2 + 0.75 * math.sin(math.pi * k / 40), 4.1 - 1.05 * math.cos(math.pi * k / 40)) for k in range(81)], closed=True, color=GREY, width=1.4,
           fill=tint(GREY, 0.8))
    c.path([(2.2 + 0.90 * math.sin(math.pi * k / 40), 4.1 - 1.25 * math.cos(math.pi * k / 40)) for k in range(81)], closed=True, color=AMBER, width=0.8,
           fill=tint(AMBER, 0.55), layer=BACK)
    c.path([(1.80, 3.02), (2.12, 2.3), (2.14, 1.3), (2.26, 1.3), (2.28, 2.3), (2.60, 3.02)], closed=True, color=AMBER, width=0.8, fill=tint(AMBER, 0.55))
    words(c, 2.2, 0.75, "a thread of syrup")
    # the layers beside the metal
    hatch(c, 4.75, 1.3, 5.15, 5.8)
    for k in range(4):
        x0 = 5.15 + 0.85 * k
        rect(c, x0, 1.3, x0 + 0.85, 5.8, colour=tint(AMBER, 0.4), fill=AMBER, k=0.92 - 0.06 * (k % 2), width=0.5, layer=BACK)
        u = 1 - (1 - (k + 0.5) / 4) ** 2
        c.arrow((x0 + 0.42, 5.4), (x0 + 0.42, 5.4 - 2.0 * u), color="ink", width=1.3)
        for j in range(3):
            dot(c, x0 + (0.22, 0.6, 0.3)[j], (1.65, 2.2, 2.75)[j], 0.07, AMBER)
    for x, y in ((8.05, 1.9), (7.2, 2.5), (6.35, 1.9)):
        flux(c, (x + 0.12, y), (x - 0.42, y), "momentum", width=1.4)
    words(c, 6.75, 0.75, "metal, slow, fast")
    g = graph(c, (10.0, 1.3, 12.7, 5.8), (0, 1), (0, 1.15), [], [], "from metal to face", "speed", low=0.55)
    c.path([g(k / 40, 1 - (1 - k / 40) ** 2) for k in range(41)], color=MOMENTUM, width=1.9)
    dot(c, *g(0, 0), 0.09, MOMENTUM)
    dot(c, *g(1, 1), 0.09, MOMENTUM)


@figure("t2-02-look-here-first", size=(FULL, 2.7), kind="drawing",
        alt="In the middle a gap between two plates. The upper plate moves, the lower one stands, and an arrow goes down through the gap. "
            "Around it in small: a film on a wall, a pipe, and a grain that sinks.")
def look(c):
    page(c, FULL, 2.7)
    gap(c, 0.7, 2.1, 6.0, 2.7, lambda s: s, scale=2.6, n=4)
    c.arrow((5.2, 5.5), (6.9, 5.5), color="ink", width=1.6)
    words(c, 5.05, 5.5, "this plate is pulled", pos="left")
    words(c, 3.7, 1.3, "this plate stands still")
    flux(c, (5.6, 4.7), (5.6, 2.2), "momentum", width=2.4)
    words(c, 5.5, 2.65, "momentum", pos="left", colour=MOMENTUM)
    # the same picture in another shape
    words(c, 10.7, 6.35, "the same in another shape")
    hatch(c, 8.95, 2.3, 9.2, 5.2)
    rect(c, 8.55, 2.3, 8.95, 5.2, colour=None, fill=AMBER, k=0.7, width=0, layer=BACK)
    c.arrow((8.65, 4.9), (8.65, 3.0), color="ink", width=1.2)
    flux(c, (8.6, 2.6), (8.95, 2.6), "momentum", width=1.4)
    words(c, 8.85, 1.7, "film")
    rect(c, 10.05, 3.1, 11.75, 4.4, colour=None, fill=BLUE, k=0.85, width=0, layer=BACK)
    hatch(c, 10.05, 4.4, 11.75, 4.65)
    hatch(c, 10.05, 2.85, 11.75, 3.1)
    c.arrow((10.15, 3.75), (11.65, 3.75), color="ink", width=1.2)
    flux(c, (10.9, 3.85), (10.9, 4.4), "momentum", width=1.4)
    flux(c, (10.9, 3.65), (10.9, 3.1), "momentum", width=1.4)
    words(c, 10.9, 1.7, "pipe")
    c.circle((12.65, 3.9), 0.24, color="ink", width=1.0, fill=tint(GREY, 0.5))
    c.arrow((12.65, 3.62), (12.65, 2.6), color="ink", width=1.2)
    for s in (1, -1):
        flux(c, (12.65 + 0.26 * s, 3.9), (12.65 + 0.68 * s, 3.9), "momentum", width=1.4)
    words(c, 12.65, 1.7, "grain")


@figure("t2-02-two-plates", size=(FULL, 2.5), kind="drawing",
        alt="Syrup between two plates. The upper plate is pulled to the right by a force. The arrows of the speed grow from zero at the "
            "lower plate to the speed of the plate at the top, and their heads lie on a straight line.")
def plates(c):
    page(c, FULL, 2.5)
    gap(c, 2.4, 1.6, 7.8, 2.9, lambda s: s, scale=4.2, n=5, start=0.14)
    c.arrow((10.2, 4.66), (12.0, 4.66), color="ink", width=2.0)
    words(c, 11.1, 5.05, "force $F$")
    c.arrow((3.49, 5.15), (7.69, 5.15), color="ink", width=1.2)
    words(c, 5.59, 5.5, "speed $u$ of the plate")
    c.arrow((2.0, 1.6), (2.0, 4.5), color="ink", width=0.7, both=True)
    words(c, 1.85, 3.05, "gap $d$", pos="left")
    words(c, 9.9, 2.0, "at the plate: speed zero", pos="left")
    words(c, 9.9, 3.05, "syrup", pos="left", colour=AMBER)
    words(c, 6.3, 0.85, "this plate stands")


@figure("t2-02-ladder-of-viscosity", size=(FULL, 2.4), kind="graph",
        alt="A line with fourteen powers of ten for the viscosity in millipascal seconds. Air is at 0.018, water at 1, blood at 2 to 9, "
            "olive oil at 56, syrup with 60 % sugar at 59, honey at 2000 to 10,000 and pitch at 230 billion.")
def ladder(c):
    page(c, FULL, 2.4)
    at = lambda v: 0.95 + 0.845 * (math.log10(v) + 2)                    # noqa: E731
    c.segment((at(0.01), 2.6), (at(1e12), 2.6), color="ink", width=1.2)
    for p in range(-2, 13):
        c.segment((at(10.0**p), 2.6), (at(10.0**p), 2.45), color="ink", width=0.8)
        words(c, at(10.0**p), 2.1, ten(p))
    words(c, 6.7, 1.35, "viscosity in mPa s")
    for a, b, name, col, h in ((0.018, 0.018, "air", GREY, 0.8), (1.0, 1.0, "water", BLUE, 0.8), (2, 9, "blood", "#B91C1C", 1.8),
                               (56, 59, "", AMBER, 2.3), (2000, 10000, "honey", AMBER, 0.8),
                               (2.3e11, 2.3e11, "pitch", "ink", 0.8)):
        m = (at(a) + at(b)) / 2
        c.segment((m, 2.7), (m, 2.6 + h), color=col, width=0.7)
        if a == b:
            dot(c, m, 2.6, 0.1, col)
        else:
            rect(c, at(a), 2.5, at(b), 2.7, colour=col, fill=col, k=0.3)
        if name:
            words(c, m, 2.85 + h, name, colour=col)
    words(c, at(57), 5.2, "olive oil", colour=GREEN)
    words(c, at(57), 5.65, "syrup, 60\\% sugar", colour=AMBER)
    c.segment((at(3e4), 4.6), (at(5e10), 4.6), color=GREY, width=0.7, dash="dashed")
    words(c, at(4e7), 4.95, "seven powers of ten", colour="mutedtext")


@figure("t2-02-stress-against-rate", size=(FULL, 2.9), kind="graph",
        alt="Shear stress in pascals against the shear rate from 0 to 100 in 1/s. Three straight lines through zero. Olive oil reaches "
            "5.6, syrup with 50 % sugar 1.6 and water 0.1.")
def rate(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.2, 1.4, 10.0, 6.3), (0, 100), (0, 6), [0, 20, 40, 60, 80, 100], [0, 2, 4, 6], "shear rate in 1/s", "shear stress in Pa")
    for eta, name, col in ((0.056, "olive oil", GREEN), (0.0155, "syrup, 50\\% sugar", AMBER), (0.001, "water", BLUE)):
        c.path([g(0, 0), g(100, 100 * eta)], color=col, width=1.9)
        words(c, g(100, 0)[0] + 0.2, g(0, 100 * eta)[1] + (0.12 if eta < 0.01 else 0), name, pos="right", colour=col)
    c.path([g(40, 40 * 0.056), g(80, 40 * 0.056), g(80, 80 * 0.056)], color=GREY, width=0.7, dash="dashed")
    words(c, g(81, 0)[0], g(0, 3.1)[1], "slope: 56 mPa s", pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "computed")


@figure("t2-02-cold-and-warm-syrup", size=(FULL, 3.1), kind="graph",
        alt="Viscosity from 0 to 40 °C with an upright axis in powers of ten. The dots of the syrup with 60 % sugar fall from 237 to 21 "
            "millipascal seconds. The line of the water falls from 1.8 to 0.65.")
def warm(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.3, 1.4, 10.4, 6.8), (0, 40), (-0.5, 2.7), [0, 10, 20, 30, 40], [0, 1, 2], "temperature in °C", "viscosity in mPa s",
              yticklabels=["1", "10", "100"])
    pts = [(t, math.log10(v)) for t, v in zip(SYRUP_T, SYRUP_60)]
    c.path([g(*p) for p in pts], color=AMBER, width=1.0, dash="dashed")
    for p in pts:
        dot(c, *g(*p), 0.1, AMBER)
    c.path([g(t, math.log10(v)) for t, v in water_table() if t <= 40], color=BLUE, width=1.9)
    words(c, 10.65, g(0, pts[-1][1])[1], ["syrup,", "60\\% sugar"], pos="right", colour=AMBER)
    words(c, 10.65, g(0, math.log10(0.653))[1], "water", pos="right", colour=BLUE)
    for k, a, b in ((0, "237", "21"), (1, "1.8", "0.65")):
        y0, y1 = (pts[0][1], pts[-1][1]) if k == 0 else (math.log10(1.792), math.log10(0.653))
        words(c, g(1.2, 0)[0], g(0, y0)[1] + 0.32, a, pos="right", colour=(AMBER, BLUE)[k])
        words(c, g(39.2, 0)[0], g(0, y1)[1] + 0.32, b, pos="left", colour=(AMBER, BLUE)[k])
    says(c, 13.2, 0.3, "measured (dots)")
