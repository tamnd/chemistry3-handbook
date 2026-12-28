"""P9, Chapter 4: splittings of the halogens, lifetimes, late light against oxygen and against warmth."""

from _p9_aft import ball, np, rings, words
from _p9_jab import FINE, FULL, GLOW, GREY, HEAT, INK, SPIN, TAU, Plot, bold, card, dot, figure, math, page, power, ring, rows, tint

COLOURS = "real"
KB = 8.617333262e-5                      # eV/K
LEVELS = {r["atom"]: (int(r["protons"]), float(r["distance_per_cm"])) for r in rows("halogen-levels", "extract", "levels.csv")}
LIFE = {r["atom_at_the_edge"]: float(r["lifetime_s"]) for r in rows("halogen-levels", "extract", "lifetimes.csv")}


def wait(t, depth, s=1e12):
    """Waiting time in a trap, @eq:aft-trap, at t degrees Celsius."""
    return np.exp(depth / (KB * (np.asarray(t, float) + 273.15))) / s


@figure("p9-04-halogens-split-their-level", size=(FULL, 3.2), aspect="auto", kind="energy-profile",
        alt="Four pairs of levels on one scale in reciprocal centimetres, each with a lower level at zero. The upper level lies at 404 for fluorine, 882 for chlorine, 3685 for bromine and 7603 for iodine.")
def halogens(c):
    """P9, Chapter 4, fig:aft-halogens."""
    want = {"fluorine": 404.141, "chlorine": 882.35, "bromine": 3685.24, "iodine": 7603.15}
    assert {k: v[1] for k, v in LEVELS.items()} == want
    page(c, FULL, 3.2)
    f = Plot(c, (1.5, 1.3, 13.2, 7.25), (0, 4), (0, 8000))
    f.axes(yticks=(0, 2000, 4000, 6000, 8000), ylabel="energy above the lowest level, cm$^{-1}$", bottom=False)
    for k, (name, (z, v)) in enumerate(LEVELS.items()):
        a, b = f.at(k + 0.2, 0)[0], f.at(k + 0.75, 0)[0]
        y0, y1 = f.at(0, 0)[1], f.at(0, v)[1]
        c.segment((a, y0), (b, y0), color=INK, width=2.4)
        c.segment((a, y1), (b, y1), color=SPIN, width=2.4)
        if v > 1000:
            c.arrow(((a + b) / 2, y0 + 0.05), ((a + b) / 2, y1 - 0.05), color=GREY, width=1.0)
        words(c, (a + b) / 2, y1 + 0.3, f"{v:.2f}", color=SPIN)
        words(c, (a + b) / 2, 0.8, name)
        words(c, (a + b) / 2, 0.32, f"{z} protons", color=GREY)


@figure("p9-04-square-of-a-ratio", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Lifetime against the spin-orbit distance on two scales with powers of ten. A filled dot for fluorine at 404 and about 1 second. A filled dot for bromine at 3685 and 6.3 milliseconds. A dashed line through bromine falls with the square; at fluorine it passes at half a second. A pale band at about 1 second is the copy with hydrogen.")
def square(c):
    """P9, Chapter 4, fig:aft-square."""
    f_, br = LEVELS["fluorine"][1], LEVELS["bromine"][1]
    assert LIFE["bromine"] == 0.0063 and LIFE["fluorine"] == 1.0 and LIFE["hydrogen"] == 1.0
    at_f = LIFE["bromine"] * (br / f_) ** 2
    assert round(at_f, 2) == 0.52
    page(c, FULL, 3.1)
    f = Plot(c, (1.7, 1.25, 13.0, 7.2), (math.log10(200), 4), (-3, 0.7))
    f.axes(ylabel="lifetime of the late light, s")
    for e in (-3, -2, -1, 0):
        y = f.at(0, e)[1]
        c.segment((1.61, y), (1.7, y), color=INK, width=0.6)
        words(c, 1.52, y, power(e) if e else "1", pos="left", size=FINE, tick=True)
    for x in (200, 500, 1000, 2000, 5000, 10000):
        u = f.at(math.log10(x), 0)[0]
        c.segment((u, 1.16), (u, 1.25), color=INK, width=0.6)
        words(c, u, 0.93, f"{x}", size=FINE, tick=True)
    words(c, 7.35, 0.4, "distance of the two levels of the halogen atom, cm$^{-1}$")
    a, b = f.at(math.log10(200), math.log10(0.85)), f.at(4, math.log10(1.18))
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GREY, 0.8), color=None)
    words(c, 12.9, f.at(0, 0.27)[1], "copy with hydrogen, about 1.0 s", pos="left", color=GREY)
    xs = np.linspace(math.log10(260), 3.95, 50)
    f.points(xs, math.log10(LIFE["bromine"]) - 2 * (xs - math.log10(br)), color=SPIN, width=1.4, dash="dashed")
    for x, y, s in ((f_, LIFE["fluorine"], "fluorine, about 1.0 s"), (br, LIFE["bromine"], "bromine, 6.3 ms")):
        p = f.at(math.log10(x), math.log10(y))
        dot(c, *p)
        words(c, p[0] + 0.3, p[1] + 0.42, s, pos="right")
    u = f.at(math.log10(900), -1.05)
    words(c, u[0] - 0.4, u[1], "falls with the square,", pos="left", color=SPIN)
    words(c, u[0] - 0.4, u[1] - 0.46, "a model", pos="left", color=SPIN)


@figure("p9-04-heavy-neighbour-is-enough", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Two fields. The same excited molecule sits among chains of a plastic. Left: plain chains, and the bar below says 400 milliseconds. Right: each ring of the chains carries a dark ball, a bromine atom, and the bar says 108 milliseconds.")
def neighbour(c):
    """P9, Chapter 4, fig:aft-neighbour."""
    page(c, FULL, 2.8)
    for k, (head, life) in enumerate((("polystyrene", 400), ("polystyrene with bromine", 108))):
        x = 0.1 + 6.68 * k
        card(c, x, 0.1, x + 6.55, 7.0)
        words(c, x + 3.27, 6.6, bold(head))
        for y, s in ((5.8, -1), (2.2, 1)):
            pts = [(x + 0.4 + 0.52 * n, y + (0.14 if n % 2 else -0.14)) for n in range(12)]
            c.path(pts, color=GREY, width=1.8)
            for n in range(1, 12, 2):
                u, v = pts[n][0], y + 0.62 * s
                hexa = [(u + 0.26 * math.sin(math.pi * q / 3), v + 0.26 * math.cos(math.pi * q / 3)) for q in range(6)]
                c.segment(pts[n], (u, v - 0.26 * s), color=GREY, width=1.1)
                c.path([*hexa, hexa[0]], color=GREY, width=1.1)
                if k:
                    c.segment((u, v + 0.26 * s), (u, v + 0.4 * s), color=INK, width=1.1)
                    c.circle((u, v + 0.52 * s), 0.15, fill="#7F1D1D", color=INK, width=0.7)
        ball(c, x + 3.27, 4.0, 0.4, excited=True)
        words(c, x + 3.85, 4.0, "NPB", pos="right", color=SPIN)
        c.polygon([(x + 0.5, 0.75), (x + 0.5 + 4.0 * life / 400, 0.75), (x + 0.5 + 4.0 * life / 400, 1.15), (x + 0.5, 1.15)], fill=tint(SPIN, 0.45), color=SPIN, width=1.0)
        words(c, x + 0.65 + 4.0 * life / 400, 0.95, f"{life} ms", pos="right", color=SPIN)


@figure("p9-04-check-order-the-lifetimes", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Three molecules of two fused rings of carbon, alike except for the atom at the edge. A carries bromine, B chlorine, C iodine.")
def order(c):
    """P9, Chapter 4, fig:aft-check-order."""
    page(c, FULL, 1.8)
    for k, (s, atom) in enumerate((("A", "Br"), ("B", "Cl"), ("C", "I"))):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 4.45)
        words(c, x + 0.45, 3.95, bold(s), size="large")
        u, v = rings(c, x + 1.85, 1.95, 0.72)
        c.segment((u, v), (u + 0.42, v + 0.25), color=INK, width=1.6)
        words(c, u + 0.52, v + 0.38, atom, pos="right", size="large")


@figure("p9-04-glow-and-afterglow", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left: a sketch of a spectrum with a blue band near the violet end and an orange band to the red of it. Right: the light that is left against time on a scale from a tenth of a nanosecond to ten seconds. The blue curve falls at about 2 nanoseconds, the orange one at about 1 second.")
def both(c):
    """P9, Chapter 4, fig:aft-two-bands. A sketch; 2 ns is the dye of Chapter 2 and 1 s the frozen glass."""
    page(c, FULL, 2.9)
    f = Plot(c, (0.5, 1.2, 5.9, 6.6), (380, 640), (0, 1.15))
    f.axes(ylabel="light")
    words(c, 0.6, 0.75, "violet", pos="right")
    words(c, 5.9, 0.75, "red", pos="left")
    words(c, 3.2, 0.3, "wavelength")
    f.curve(lambda x: np.exp(-(((x - 440) / 22) ** 2)) + 0.45 * np.exp(-(((x - 468) / 20) ** 2)), color=GLOW, width=1.8)
    f.curve(lambda x: 0.55 * np.exp(-(((x - 540) / 24) ** 2)) + 0.3 * np.exp(-(((x - 575) / 24) ** 2)), color=SPIN, width=1.8)
    words(c, f.at(462, 0)[0], f.at(0, 0.95)[1], "glow", pos="right", color=GLOW)
    words(c, f.at(545, 0)[0], f.at(0, 0.7)[1], "afterglow", color=SPIN)
    g = Plot(c, (7.5, 1.2, 13.1, 6.6), (-10, 1), (0, 1.15))
    g.axes(ylabel="part of the light that is left")
    for e, s in ((-9, "1 ns"), (-6, "1 µs"), (-3, "1 ms"), (0, "1 s")):
        u = g.at(e, 0)[0]
        c.segment((u, 1.11), (u, 1.2), color=INK, width=0.6)
        words(c, u, 0.85, s, size=FINE, tick=True)
    for v in (0, 1):
        words(c, 7.34, g.at(0, v)[1], str(v), pos="left", size=FINE, tick=True)
    words(c, 10.3, 0.3, "time after the flash")
    for tau, h in ((TAU * 1e-9, GLOW), (1.0, SPIN)):
        g.curve(lambda e, tau=tau: np.exp(-(10.0**e) / tau), color=h, width=1.8)
    words(c, g.at(-8.0, 0)[0], g.at(0, 0.5)[1], "glow", pos="right", color=GLOW)
    words(c, g.at(-0.45, 0)[0], g.at(0, 0.5)[1], "afterglow", pos="left", color=SPIN)
    words(c, 5.9, 6.45, "sketch, not measured", pos="left", color=GREY)


@figure("p9-04-air-comes-in", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Share of the late light against dissolved oxygen on a scale of powers of ten from 0.0001 to 1 millimole per litre. The curve starts close to 100 percent, falls to one half at 0.0012 and is close to zero at 0.05. A dashed line at 0.28 marks water that has stood in air; 0.4 percent is left there.")
def air(c):
    """P9, Chapter 4, fig:aft-air."""
    k = 7.4e9 / 9
    left = 1 / (1 + 1e-3 * k * 9.1e-3 / 31.998)
    half = 1e3 / k * 1e3
    assert round(100 * left, 2) == 0.43 and round(half, 4) == 0.0012
    page(c, FULL, 2.9)
    f = Plot(c, (1.6, 1.25, 13.0, 6.7), (-4, 0), (0, 108))
    f.axes(yticks=(0, 25, 50, 75, 100), ylabel="share of the late light that is left, \\%")
    for e in range(-4, 1):
        u = f.at(e, 0)[0]
        c.segment((u, 1.16), (u, 1.25), color=INK, width=0.6)
        words(c, u, 0.9, "1" if e == 0 else f"{10.0**e:.{-e}f}", size=FINE, tick=True)
    words(c, 7.3, 0.35, "dissolved oxygen, mmol/L")
    f.curve(lambda e: 100 / (1 + 1e-3 * k * 10.0**e * 1e-3), color=SPIN, width=2.0)
    q = math.log10(9.1 / 31.998)
    f.upright(q, 0, 80, color=GREY, width=1.2)
    words(c, f.at(q, 0)[0], f.at(0, 92)[1], "water in air", color=GREY)
    words(c, f.at(q, 0)[0] - 0.2, f.at(0, 12)[1], "0.4 \\% left", pos="left", color=SPIN)
    p = f.at(math.log10(half), 50)
    ring(c, *p, color=SPIN)
    words(c, p[0] + 0.3, p[1] + 0.15, "one half at 0.0012", pos="right", color=SPIN)
    words(c, f.at(-3.9, 0)[0], f.at(0, 20)[1], "a model", pos="right", color=GREY)


@figure("p9-04-cold-room-warm-room", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Waiting time in a trap against the temperature from 0 to 45 degrees Celsius, on a scale of powers of ten. Three falling lines for traps 0.75, 0.85 and 0.95 electronvolts deep. Three rings on the middle line: 2500 seconds at 5 degrees, 230 seconds at 25 degrees and 65 seconds at 37 degrees.")
def rooms(c):
    """P9, Chapter 4, fig:aft-cold-warm."""
    marks = {5: 2500, 25: 230, 37: 65}
    for t, v in marks.items():
        assert abs(float(wait(t, 0.85)) / v - 1) < 0.02
    page(c, FULL, 3.2)
    f = Plot(c, (1.6, 1.25, 11.2, 7.4), (0, 45), (-0.3, 6))
    f.axes(xticks=(0, 10, 20, 30, 40), xlabel="temperature, °C", ylabel="waiting time, s")
    for e in range(7):
        y = f.at(0, e)[1]
        c.segment((1.51, y), (1.6, y), color=INK, width=0.6)
        words(c, 1.42, y, power(e) if e > 1 else str(10**e), pos="left", size=FINE, tick=True)
    for depth, h, w in ((0.95, INK, 1.5), (0.85, SPIN, 2.2), (0.75, HEAT, 1.5)):
        f.curve(lambda t, depth=depth: np.log10(wait(t, depth)), color=h, width=w)
        words(c, 11.35, f.at(0, float(np.log10(wait(45, depth))))[1], f"{depth:.2f} eV", pos="right", color=h)
    for t, v in marks.items():
        p = f.at(t, float(np.log10(wait(t, 0.85))))
        ring(c, *p, color=SPIN)
        words(c, p[0] + (0.2 if t > 5 else -0.1), p[1] + (0.33 if t > 5 else -0.4), f"{v} s", pos="right" if t > 5 else "center", color=SPIN)
    for v, s in ((60, "a minute"), (3600, "an hour"), (86400, "a day")):
        y = f.at(0, math.log10(v))[1]
        c.segment((1.6, y), (11.2, y), color=GREY, width=0.5, dash="dotted")
        words(c, 5.4 if v == 60 else 11.1, y + 0.2, s, pos="left", color=GREY, size=FINE, tick=True)


@figure("p9-04-problem-three-decays", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Three graphs of light against time. A, cold: the light falls from 100 to 37 after 1.6 seconds, on a plain scale to 6 seconds. B, warm: it falls from 100 to 37 after 0.25 seconds, on a plain scale to 1 second. C: on a scale of powers of ten from 10 to 1000 the light falls steeply in the first 200 seconds and then in a straight line with a smaller slope to 13.5 at 2400 seconds.")
def decays(c):
    """P9, Chapter 4, fig:aft-problem-decays."""
    page(c, FULL, 2.8)
    for k, (head, tau, end, ticks) in enumerate((("A  cold", 1.6, 6, (0, 2, 4, 6)), ("B  warm", 0.25, 1, (0, 0.25, 0.5, 0.75, 1)))):
        x = 0.85 + 4.35 * k
        f = Plot(c, (x, 1.2, x + 3.4, 5.7), (0, end), (0, 100))
        for v in (20, 40, 60, 80, 100):
            f.level(v, color="#D1D5DB", width=0.5, dash="solid")
        for n in range(1, 13 if k == 0 else 9):
            f.upright(n * (0.5 if k == 0 else 0.125), color="#D1D5DB", width=0.5, dash="solid")
        f.axes(xticks=ticks, yticks=(0, 20, 40, 60, 80, 100), xlabel="time, s")
        f.curve(lambda t, tau=tau: 100 * np.exp(-t / tau), color=SPIN, width=1.9)
        words(c, x + 1.7, 6.6, bold(head))
        words(c, x - 0.6, 6.05, "light", pos="right")
    g = Plot(c, (9.85, 1.2, 13.2, 5.7), (0, 2400), (1, 3))
    for e in (1, 2):
        for m in range(2, 11):
            g.level(e + math.log10(m), color="#D1D5DB", width=0.5, dash="solid")
    for t in range(300, 2401, 300):
        g.upright(t, color="#D1D5DB", width=0.5, dash="solid")
    g.axes(xticks=(0, 600, 1200, 1800, 2400), xlabel="time, s")
    for e in (1, 2, 3):
        words(c, 9.7, g.at(0, e)[1], str(10**e), pos="left", size=FINE, tick=True)
    fall = {0: 1000, 30: 643, 60: 426, 120: 212, 180: 131, 300: 83.9, 600: 60.7, 1200: 36.8, 2400: 13.5}
    for t, v in fall.items():
        assert abs((900 * math.exp(-t / 60) + 100 * math.exp(-t / 1200)) / v - 1) < 0.005
    g.curve(lambda t: np.log10(900 * np.exp(-t / 60) + 100 * np.exp(-t / 1200)), color=SPIN, width=1.9)
    words(c, 11.5, 6.6, bold("C  a powder"))
    words(c, 9.25, 6.05, "light", pos="right")
