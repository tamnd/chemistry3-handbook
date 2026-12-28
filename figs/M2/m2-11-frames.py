"""M2 Chapter 11, Sections 11.4 to 11.6: the jump of silver iodide, its places, frames with ions that run, zirconia between two gases, and four ways through a frame."""

import numpy as np
from _m2 import Scene
from _m2_11 import *
from chb.figlib import WIDE

EDGES = [((i, j, 0), (i, j, 1)) for i in (0, 1) for j in (0, 1)] + [((i, 0, j), (i, 1, j)) for i in (0, 1) for j in (0, 1)] + [((0, i, j), (1, i, j)) for i in (0, 1) for j in (0, 1)]
IODIDE = {"fill": tint(OTHERNEG, 0.8), "color": OTHERNEG, "width": 0.9}
OXIDE = {"fill": tint(NEG, 0.8), "color": NEG, "width": 0.9}


@figure("m2-11-silver-iodide-jumps", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Conductivity of silver iodide on a scale of powers of ten against the temperature from 80 to 200 degrees Celsius. Up to 147 degrees a line rises slowly to about 0.03 siemens per metre. There it jumps about 4000 times to about 100 and stays nearly level. A dashed line for sea water lies at 5.")
def jumps(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.55, 1.25, 7.6, 4.6, (80, 200), (-3, 3), (80, 100, 120, 140, 160, 180, 200), range(-3, 4), "temperature in °C", "conductivity in S/m", ywords=[tens(k) for k in range(-3, 4)])
    low, high = math.log10(100 / 4000), 2.0
    curve(c, at, lambda t: low - 3500 * (1 / (t + 273.15) - 1 / 420.15), 84, 147, TEAL, 2.4)
    curve(c, at, lambda t: high - 500 * (1 / (t + 273.15) - 1 / 420.15), 147, 197, ROSE, 2.4)
    c.arrow(at(147, low + 0.1), at(147, high - 0.1), color="ink", width=1.6)
    c.segment(at(80, math.log10(5)), at(200, math.log10(5)), color=BLUE, width=1.0, dash="dashed")
    words(c, at(82, 0)[0], at(0, 1.0)[1], "sea water", "right", BLUE)
    words(c, at(150, 0)[0], at(0, 0.1)[1], "4000 times", "right")
    for y, ink, rows in ((4.75, ROSE, ("hot form: silver ions", "run between the iodide")), (2.35, TEAL, ("cold form: each silver", "ion on its own place"))):
        lines(c, 9.35, y, rows, "right", ink)
    note(c, 13.35, 0.4, "slopes drawn by eye")


@figure("m2-11-more-places-than-ions", size=(FULL, 2.6), aspect="auto", kind="crystal",
        alt="A cube with large iodide ions at its corners and in its middle. On each of the three faces that one sees there are four small places. Two of these twelve places hold a silver ion, and ten are dashed rings. A thin line joins the four places of each face to a square.")
def places(c):
    page(c, FULL, 2.6)
    v = Scene(c, (3.8, 3.3), 3.8, 18, 24)
    faces = [max((0, 1), key=lambda k, a=a: v.deep([k if i == a else 0.5 for i in range(3)])) for a in range(3)]
    for p, q in EDGES:
        c.segment(v.on(p), v.on(q), color="#9CA3AF", width=1.0)
    balls = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)] + [(.5, .5, .5)]
    for p in sorted(balls, key=v.deep):
        c.circle(v.on(p), 0.5 if p == (.5, .5, .5) else 0.4, **IODIDE)
        words(c, *v.on(p), "$-$")
    for a, k in enumerate(faces):
        ring = []
        for s, t in ((.5, .25), (.75, .5), (.5, .75), (.25, .5)):
            p = [s, t]
            p.insert(a, k)
            ring.append(v.on(p))
        c.path([*ring, ring[0]], color="#D7A98F", width=1.0)
        for n, p in enumerate(ring):
            if (a, n) in ((0, 1), (2, 2)):
                ion(c, *p, "Ag+", 0.56)
            else:
                c.circle(p, 0.15, fill="white", color=RED, width=1.2, dash="dashed")
    for y, t, n in ((4.6, "iodide ions in the cell", "2"), (3.9, "silver ions in the cell", "2"), (3.2, "places for silver", "12"), (2.5, "empty places", "10")):
        words(c, 7.6, y, t, "right")
        words(c, 13.1, y, n, "left")
    c.segment((7.6, 2.85), (13.1, 2.85), color=PALE, width=0.8)
    note(c, 13.35, 0.4, "each face belongs to two cells, so three faces show all")


@figure("m2-11-frame-and-flow", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Left, a square frame of iodide ions, and four silver ions with the crooked ways that they came between them. Right, two dense blocks of aluminium oxide with a loose layer between them, in which sodium ions move to the left and to the right among a few oxide ions.")
def frame(c):
    page(c, FULL, 2.7)
    s, x0, y0 = 1.05, 1.0, 1.4
    for i in range(5):
        for j in range(5):
            c.circle((x0 + s * i, y0 + s * j), 0.36, **IODIDE)
    rng = random.Random(4)
    for (i, j), ink in (((0, 0), "#C2410C"), ((3, 1), "#D97706"), ((0, 3), "#B45309"), ((3, 3), "#E11D48")):
        way = [(i, j)]
        while len(way) < 9:
            di, dj = rng.choice(((1, 0), (-1, 0), (0, 1), (0, -1)))
            p = (way[-1][0] + di, way[-1][1] + dj)
            if 0 <= p[0] <= 3 and 0 <= p[1] <= 3:
                way.append(p)
        pts = [(x0 + s * (a + 0.5) + rng.uniform(-0.09, 0.09), y0 + s * (b + 0.5) + rng.uniform(-0.09, 0.09)) for a, b in way]
        c.path(pts, color=ink, width=1.3)
        ion(c, *pts[-1], "Ag+", 0.5)
    words(c, x0 + 2 * s, 0.55, "silver iodide, hot")
    c.segment((6.55, 0.4), (6.55, 6.4), color=PALE, width=0.8)
    for y in (1.35, 4.75):
        c.polygon([(7.1, y), (13.0, y), (13.0, y + 1.35), (7.1, y + 1.35)], fill=tint(GREY, 0.82), color=GREY, width=1.0)
        words(c, 10.05, y + 0.68, "dense block of Al and O")
    for k in range(4):
        c.circle((7.75 + 1.53 * k, 3.72), 0.33, **OXIDE)
    for k, d in ((0, 1), (1, -1), (2, 1)):
        x = 8.52 + 1.53 * k
        ion(c, x, 3.4 if d > 0 else 4.0, "Na+", 0.58)
        c.arrow((x - 0.4 * d, 4.4 if d > 0 else 3.0), (x + 0.4 * d, 4.4 if d > 0 else 3.0), color=RED, width=1.4)
    words(c, 10.05, 0.55, "beta-alumina: only in the loose layer")


@figure("m2-11-check-three-marks", size=(WIDE, 1.95), aspect="auto", kind="drawing",
        alt="A table of four invented solids. P: 1 place for one ion, hill 0.12 electronvolts, solid. Q: 5 places, hill 0.15, solid. R: 5 places, hill 0.95, solid. S: 5 places, hill 0.15, melted.")
def marks(c):
    page(c, WIDE, 1.95)
    table(c, 0.5, 4.6, (1.7, 3.0, 2.6, 2.5), (("solid", "places for one ion", "hill in eV", "the frame"), ("P", "1", "0.12", "stays"), ("Q", "5", "0.15", "stays"), ("R", "5", "0.95", "stays"), ("S", "5", "0.15", "has melted")), 0.72)
    note(c, 10.6, 0.45, "invented")


@figure("m2-11-oxygen-through-gaps", size=(FULL, 2.85), aspect="auto", kind="particles",
        alt="A wall of zirconia between two gases. At the left there are many oxygen molecules, at the right few. In the wall oxide ions stand between metal ions, three places are empty, and bent arrows show oxide ions that hop towards the right. Electrons go through a wire above the wall from right to left, past a meter with the letter V.")
def through(c):
    page(c, FULL, 2.85)
    x0, y0, s = 5.05, 1.45, 0.86
    for i in range(5):
        for j in range(5):
            x, y = x0 + s * i, y0 + s * j * 0.92
            if (i + j) % 2:
                c.circle((x, y), 0.17, fill=tint(OTHER if (i, j) in ((1, 2), (3, 2), (2, 1)) else POS, 0.45), color=OTHER if (i, j) in ((1, 2), (3, 2), (2, 1)) else POS, width=0.8)
            elif (i, j) in ((1, 3), (3, 1), (4, 2)):
                c.circle((x, y), 0.32, fill="white", color=NEG, width=1.4, dash="dashed")
            else:
                c.circle((x, y), 0.32, **OXIDE)
    for (a, b), (p, q) in (((0, 2), (1, 3)), ((2, 2), (3, 1)), ((3, 3), (4, 2))):
        arrow(c, (x0 + s * a + 0.2, y0 + 0.92 * s * b + (0.24 if q > b else -0.24)), (x0 + s * p - 0.24, y0 + 0.92 * s * q + (-0.2 if q > b else 0.2)), RED, 0, 1.7)
    for x in (4.38, 9.16):
        c.polygon([(x - 0.13, 1.0), (x + 0.13, 1.0), (x + 0.13, 5.1), (x - 0.13, 5.1)], fill=tint(GREY, 0.55), color=GREY, width=0.8)
    c.path([(4.38, 5.1), (4.38, 6.2), (6.2, 6.2)], color=EDGE, width=1.3)
    c.path([(9.16, 5.1), (9.16, 6.2), (7.34, 6.2)], color=EDGE, width=1.3)
    c.circle((6.77, 6.2), 0.57, fill="white", color=EDGE, width=1.4)
    words(c, 6.77, 6.2, "$V$")
    for x in (5.5, 8.4):
        electron(c, x, 6.2)
        c.arrow((x + 0.35, 6.62), (x - 0.45, 6.62), color="#111827", width=1.2)
    rng, put = random.Random(3), []
    for lo, hi, n in ((0.7, 3.7, 9), (9.85, 12.7, 2)):
        k = 0
        while k < n:
            p = (rng.uniform(lo, hi), rng.uniform(1.5, 4.8))
            if all(math.dist(p, q) > 0.85 for q in put):
                put.append(p)
                k += 1
                a = rng.uniform(0, math.pi)
                for d in (-0.15, 0.15):
                    c.circle((p[0] + d * math.cos(a), p[1] + d * math.sin(a)), 0.21, **OXIDE)
    words(c, 2.2, 5.45, "much oxygen")
    words(c, 11.3, 5.45, "little oxygen")
    words(c, 6.77, 0.5, "zirconia with empty oxygen places")
    words(c, 2.2, 0.85, "O$_2$ + 4 e$^-$ → 2 O$^{2-}$")
    words(c, 11.4, 0.85, "2 O$^{2-}$ → O$_2$ + 4 e$^-$")


@figure("m2-11-voltage-from-two-airs", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Voltage in volts against the pressure of oxygen in the gas, from 1 bar down to 10 to the minus 20 bar, with air on the other side. Two straight lines start at zero near 0.21 bar. At 1000 kelvin the line rises to 0.96 volts at 10 to the minus 20, and at 800 kelvin to 0.77 volts. A ring lies at 1 percent of oxygen and 0.066 volts.")
def airs(c):
    page(c, FULL, 2.6)
    at = plot(c, 1.45, 1.25, 7.9, 4.6, (0, 20), (0, 1), (0, 5, 10, 15, 20), (0, 0.2, 0.4, 0.6, 0.8, 1), "oxygen in the gas, in bar", "voltage in V", xwords=["1", tens(-5), tens(-10), tens(-15), tens(-20)])
    for t, ink in ((1000, ROSE), (800, TEAL)):
        k = 8.314463 * t / 4 / 96485.33
        start = -math.log10(0.21)
        curve(c, at, lambda x, k=k: k * (math.log(0.21) + x * math.log(10)), start, 20, ink, 2.4)
        words(c, 9.45, at(0, k * (math.log(0.21) + 20 * math.log(10)))[1], f"{t} K", "right", ink)
    p = at(2, 0.0656)
    dot(c, p, ROSE, 0.12, True)
    words(c, p[0] + 0.25, p[1] - 0.12, "1 percent of oxygen", "right")
    lines(c, 10.9, 4.3, ("air on the", "other side,", "with 0.21 bar"), colour="mutedtext", pos="right")


@figure("m2-11-sensor-in-a-car", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="A pipe with exhaust gas from left to right. From above a small ceramic finger closed at its lower end reaches into the gas. Inside the finger is air. Its wall is zirconia with a thin layer of platinum on both sides, and wires go from the two layers to a meter.")
def car(c):
    page(c, FULL, 2.75)
    c.polygon([(0.5, 0.75), (8.9, 0.75), (8.9, 3.6), (0.5, 3.6)], fill=tint(GREY, 0.86), color="white", width=0.1)
    for a, b, y in ((0.5, 8.9, 0.75), (0.5, 3.5, 3.6), (5.9, 8.9, 3.6)):
        c.segment((a, y), (b, y), color=EDGE, width=2.6)
    for y in (1.35, 2.2, 3.0):
        c.arrow((0.8, y), (2.0, y), color=GREY, width=1.6)
        c.arrow((7.3, y), (8.5, y), color=GREY, width=1.6)

    def cup(w, low, top):
        r = w
        return [(4.7 - w, top)] + [(4.7 - r * math.cos(math.pi * k / 30), low + r - r * math.sin(math.pi * k / 30)) for k in range(31)] + [(4.7 + w, top)]
    c.polygon(cup(0.98, 1.05, 5.5), fill=tint(EDGE, 0.35), color=EDGE, width=0.6)
    c.polygon(cup(0.88, 1.15, 5.5), fill=tint(AMBER, 0.6), color=AMBER, width=0.8)
    c.polygon(cup(0.50, 1.53, 5.5), fill=tint(EDGE, 0.35), color=EDGE, width=0.6)
    c.polygon(cup(0.40, 1.63, 5.5), fill="#EAF4FB", color="#EAF4FB", width=0.6)
    words(c, 4.7, 3.2, "air")
    c.path([(4.25, 5.5), (4.25, 6.3), (7.0, 6.3)], color=EDGE, width=1.3)
    c.path([(5.63, 5.5), (5.63, 5.75), (7.0, 5.75)], color=EDGE, width=1.3)
    c.circle((7.45, 6.02), 0.5, fill="white", color=EDGE, width=1.4)
    words(c, 7.45, 6.02, "$V$")
    words(c, 2.0, 4.1, "exhaust pipe")
    words(c, 1.45, 0.38, "hot exhaust gas", colour="mutedtext")
    for y, t, a in ((5.15, "air from outside, 21 percent of oxygen", 4.85), (4.62, "zirconia, lets oxide ions through", 5.38), (4.09, "platinum, takes and gives electrons", 5.63)):
        c.segment((6.05, y), (a, y), color="ink", width=0.8)
        dot(c, (a, y), "ink", 0.05)
        words(c, 6.15, y, t, "right")


def way(c, x, y, s, kind, ink=TEAL):
    """Three places in a row between frame ions with the energy below: "narrow", "even", "closed" or "loose". s is the distance of two places."""
    for k in range(4):
        for up in (-1, 1):
            r = 0.40 * s
            d = {"narrow": 0.56, "even": 0.68, "closed": 0.68, "loose": 1.02}[kind] * s
            c.circle((x + s * (k - 0.5), y + up * d), r, **OXIDE)
    if kind == "closed":
        c.circle((x + 1.5 * s, y), 0.27 * s, fill=tint(EDGE, 0.35), color=EDGE, width=1.0)
    drop = 0.36 * s if kind == "loose" else 0
    c.circle((x, y - drop), 0.2 * s, fill=tint(POS, 0.45), color=POS, width=1.0)
    for k in (1, 2):
        c.circle((x + s * k, y - drop), 0.2 * s, fill="white", color=POS, width=1.1, dash="dashed")
    h = {"narrow": 1.15, "even": 0.3, "closed": 0.3, "loose": 0.95}[kind]
    base = y - 2.75 * s - 0.15

    def level(u):
        if kind == "closed" and 1 < u < 2:
            return max(h * (1 - math.cos(2 * math.pi * u)) / 2, 1.2 * (1 - math.cos(2 * math.pi * u)) / 2)
        return h * (1 - math.cos(2 * math.pi * u)) / 2
    c.path([(x + s * u, base + level(u)) for u in np.linspace(-0.4, 2.4, 160)], color=ink, width=2.2)


@figure("m2-11-windows-of-four-frames", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Four ways between rows of frame ions, each with its energy below. One: the windows are narrow, and the hills are high. Two: the windows are nearly as wide as the places, and the hills are low. Three: like two, but a foreign ion closes the way after the second place. Four: the way is so wide that the ion sits in a corner at one side, and the hills are high again.")
def windows(c):
    page(c, FULL, 2.55)
    for k, (kind, rows) in enumerate((("narrow", ("narrow windows", "high hills")), ("even", ("even windows", "low hills")), ("closed", ("a foreign ion", "closes the way")), ("loose", ("too much room:", "the ion sticks")))):
        x = 1.05 + 3.36 * k
        way(c, x, 4.55, 0.76, kind, (WRONG, RIGHT, WRONG, WRONG)[k])
        lines(c, x + 0.76, 1.2, rows)
        if k:
            c.segment((x - 0.92, 0.5), (x - 0.92, 6.2), color=PALE, width=0.8)


@figure("m2-11-problem-three-frames", size=(FULL, 1.9), aspect="auto", kind="structure",
        alt="Three frames A, B and C as ways between two rows of ions, without the energy. In A the windows are narrow. In B they are nearly as wide as the places, and all places are free. In C the way is as in B, but a foreign ion stands between the second and the third place.")
def three(c):
    page(c, FULL, 1.9)
    for k, kind in enumerate(("narrow", "even", "closed")):
        x, s = 1.3 + 4.45 * k, 0.98
        for i in range(4):
            for up in (-1, 1):
                c.circle((x + s * (i - 0.5), 2.5 + up * (0.56 if kind == "narrow" else 0.68) * s), 0.40 * s, **OXIDE)
        if kind == "closed":
            c.circle((x + 1.5 * s, 2.5), 0.27 * s, fill=tint(EDGE, 0.35), color=EDGE, width=1.0)
        c.circle((x, 2.5), 0.2 * s, fill=tint(POS, 0.45), color=POS, width=1.0)
        for i in (1, 2):
            c.circle((x + s * i, 2.5), 0.2 * s, fill="white", color=POS, width=1.1, dash="dashed")
        words(c, x + s, 4.4, "ABC"[k])
    note(c, 12.55, 0.4, "ideal frames, cut along one way")
