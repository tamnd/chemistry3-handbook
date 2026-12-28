"""P10, Chapter 11: the figures of the drop, of its skin and its charge, and of the energy. The masses are read from data/P10/masses-2020. The drops, the hill
and the crossing lines are drawings and sketches, and the page says so."""

import math

from _nuclides import STABLE, binding, name
from _p10_06 import person
from _p10_nls import BAD, BETA, FILL, FINE, FULL, GREY, INK, LABEL, MARK, NEUTRON, PROTON, RUST, TEAL, W, Plot, ball, figure, np, page, rect, tint, way, words
from _p10_spt import places, swarm

SKIN = "#2B6CB0"


@figure("p10-11-drop-with-a-skin", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="Two long drops. The left one has no charge. Arrows along its skin point inward from both ends, back to a dashed ball. The right one has plus signs inside. Arrows from its skin point inward, and longer arrows from the charges point outward at both ends.")
def skin(c):
    """P10, Chapter 11, fig:spt-drop."""
    page(c, FULL, 2.5)
    y = 3.35
    for x, charged in ((3.3, False), (10.2, True)):
        c.polygon([(x + 1.95 * math.cos(q), y + 0.80 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 121)[:-1]], fill=tint(SKIN, 0.86), color=SKIN, width=1.6, layer=FILL)
        c.circle((x, y), 1.25, color=GREY, width=0.9, dash="dashed", layer=LABEL)
        for s in (-1, 1):
            way(c, (x + s * 2.95, y - 0.3), (x + s * 2.05, y - 0.3), color=SKIN, width=1.8)
            if charged:
                way(c, (x + s * 2.05, y + 0.3), (x + s * 3.05, y + 0.3), color=RUST, width=1.8)
        if charged:
            for u, v in ((-1.55, 0.0), (-1.05, 0.38), (-1.05, -0.38), (-0.55, 0.0), (0.0, 0.48), (0.0, -0.48), (0.55, 0.0), (1.05, 0.38), (1.05, -0.38), (1.55, 0.0)):
                ball(c, x + u, y + v * 0.95, 0.17, True)
        words(c, x, 5.75, "a charged drop" if charged else "a drop without charge")
        words(c, x, 5.27, "the charges push it longer" if charged else "the skin pulls it back to a ball", color=RUST if charged else SKIN)
    words(c, 3.3, 1.35, "one effect: the skin wins", color=INK)
    words(c, 10.2, 1.35, "two effects against each other", color=INK)
    words(c, W / 2, 0.55, "blue arrows: the skin \\quad orange arrows: the charge \\quad dashed: the ball", size=FINE, color=GREY)


@figure("p10-11-skin-against-charge", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A sketch with the number of protons from 20 to 120 across and energy upward, without numbers. The line of the skin rises slowly. The line of the charge begins far lower and rises faster. They cross near 100. Iron is marked at 26, lead at 82 and uranium at 92, where the gap is small.")
def crossing(c):
    """P10, Chapter 11, fig:spt-skin-charge."""
    page(c, FULL, 2.7)
    # along the valley the mass number is about Z / 0.39 near uranium; the sketch takes M = Z / 0.40 and lets the lines meet at 100
    p = Plot(c, (1.0, 1.15, 12.4, 6.0), (15, 122), (0, 1.75))

    def surface(z):
        return (z / 100) ** (2 / 3)

    def charge(z):
        return (z / 100) ** (5 / 3)

    p.axes(xticks=(20, 40, 60, 80, 100, 120), xlabel="number of protons", ylabel="energy to change the shape a little (no scale)")
    p.curve(surface, color=SKIN, width=1.9)
    p.curve(charge, color=RUST, width=1.9)
    p.upright(100, 0, 1.0)
    for z, s in ((26, "iron"), (82, "lead"), (92, "uranium")):
        c.segment(p.at(z, charge(z)), p.at(z, surface(z)), color=INK, width=1.6)
        u, v = p.at(z, surface(z))
        words(c, u, p.at(z, charge(z))[1] - 0.32 if s == "lead" else v + 0.32, s)
    p.text(46, 0.82, "what the skin costs", color=SKIN)
    p.text(66, 0.36, "what the charge gains", color=RUST, pos="right")
    p.text(99, 0.10, "beyond it a ball no longer holds", pos="left")
    p.text(101, 1.62, "sketch", color=GREY, pos="right")
    c.circle(p.at(100, 1), 0.09, color=INK, fill="white", width=1.2, layer=LABEL)


STEPS = ((0.0, "joins"), (0.72, "swings"), (0.95, "gets long"), (1.14, "gets a waist"), (None, "parts"))


@figure("p10-11-stretch-and-part", size=(FULL, 2.35), aspect="auto", kind="mechanism",
        alt="Five pictures of a nucleus made of small balls, orange protons and pale neutrons. One: a ball, and a neutron on its way in. Two: a slightly long drop. Three: a longer drop. Four: a drop with a waist. Five: two pieces, one larger than the other, and three free neutrons that go away. Under each picture: 92 protons and 144 neutrons.")
def stretch(c):
    """P10, Chapter 11, fig:spt-stretch."""
    page(c, FULL, 2.35)
    y, s, r = 3.55, 0.92, 0.059
    xs = (1.15, 3.4, 5.95, 8.7, 11.75)
    for k, ((a, word), x) in enumerate(zip(STEPS, xs, strict=True)):
        if k < 4:
            pts, has, _ = places(a, n=235 if k == 0 else 236, z=92)
            swarm(c, x, y, s, pts, has, r)
            if k == 0:
                c.circle((x - 1.02, y + 1.35), 1.4 * r, color=INK, fill=NEUTRON, width=0.9, layer=MARK)
                way(c, (x - 0.93, y + 1.27), (x - 0.66, y + 0.97), width=1.0)
        else:
            for n, z, dx in ((144, 56, -0.82), (89, 36, 0.92)):
                pts, has, _ = places(0.0, n=n, z=z)
                swarm(c, x + dx, y, s * math.sqrt(n / 236), pts, has, r)
            for u, v in ((0.0, 1.05), (0.1, -1.1), (0.45, 1.0)):
                c.circle((x + u, y + v), 1.4 * r, color=INK, fill=NEUTRON, width=0.9, layer=MARK)
                way(c, (x + u * 1.15, y + v * 1.08), (x + u * 1.45, y + v * 1.36), width=1.0)
        words(c, x, 1.75, f"{k + 1}")
        words(c, x, 1.25, word)
    c.circle((3.0, 0.45), 0.09, color="#475569", fill=PROTON, width=0.6, layer=MARK)
    words(c, 3.2, 0.45, "92 protons", pos="right", size=FINE)
    c.circle((5.4, 0.45), 0.09, color="#475569", fill=NEUTRON, width=0.6, layer=MARK)
    words(c, 5.6, 0.45, "144 neutrons, the guest and the free ones included", pos="right", size=FINE)


def curve(c, p, dots=True):
    """The binding energy for each particle of the stable nuclides, with the usual ones of uranium."""
    pts = sorted((z + n, binding(z, z + n)) for z, n in [*STABLE, (92, 143), (92, 144)] if z + n >= p.xs[0])
    for m, e in pts:
        if p.ys[0] <= e <= p.ys[1]:
            c.point(p.at(m, e), color="#64748B", r=1.1)


@figure("p10-11-check-who-parts", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Binding energy for each particle against the mass number from 0 to 250, from 7 to 9 MeV. The points rise steeply, are highest near 60 and fall slowly. A stands at the mass number 56 on the top, B at 208 at 7.87 MeV, C at 236 at 7.59 MeV.")
def parts(c):
    """P10, Chapter 11, fig:spt-check-parts."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.1, 1.15, 13.0, 5.8), (0, 250), (7.0, 9.0))
    p.axes(xticks=(0, 50, 100, 150, 200, 250), yticks=(7, 7.5, 8, 8.5, 9), xlabel="mass number", ylabel="binding energy for each particle, MeV", fy="{:.1f}")
    curve(c, p)
    for z, m, s in ((26, 56, "A"), (82, 208, "B"), (92, 236, "C")):
        e = binding(z, m)
        c.point(p.at(m, e), color=RUST, r=3.0)
        u, v = p.at(m, e)
        words(c, u, v - 0.42 if s != "A" else v + 0.42, r"\textbf{" + s + "}", color=RUST)


@figure("p10-11-binding-curve-from-the-right", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Binding energy for each particle against the mass number from 70 to 245, from 7.4 to 8.8 MeV. The points fall slowly to the right. Uranium-235 stands at 7.591. Two arrows go from it up and to the left, one to barium-144 at 8.265 and one to krypton-89 at 8.615.")
def right_side(c):
    """P10, Chapter 11, fig:spt-binding."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.1, 1.15, 13.0, 6.5), (70, 245), (7.2, 8.9))
    p.axes(xticks=(80, 100, 120, 140, 160, 180, 200, 220, 240), yticks=(7.4, 7.6, 7.8, 8.0, 8.2, 8.4, 8.6, 8.8), xlabel="mass number", ylabel="binding energy for each particle, MeV (the scale does not begin at zero)", fy="{:.1f}")
    curve(c, p)
    u, ba, kr = (binding(92, 235), binding(56, 144), binding(36, 89))
    assert (round(u, 3), round(ba, 3), round(kr, 3)) == (7.591, 8.265, 8.615)
    for m, e, col, bend in ((144, ba, BETA, 0.25), (89, kr, TEAL, 0.9)):
        a, b = np.array(p.at(235, u)), np.array(p.at(m, e))
        side = np.array([-(b - a)[1], (b - a)[0]]) / np.hypot(*(b - a))
        q = np.linspace(0.02, 0.98, 60)[:, None]
        way_ = a + q * (b - a) + 4 * bend * q * (1 - q) * side
        c.path([tuple(v) for v in way_[:-3]], color=col, width=1.7)
        way(c, tuple(way_[-5]), tuple(way_[-1]), color=col, width=1.7)
        c.point(p.at(m, e), color=col, r=3.0)
    c.point(p.at(235, u), color=RUST, r=3.0)
    for m, e, s, v, col, pos in ((236, u, "uranium-235", "7.591", RUST, "center"), (148, ba + 0.36, "barium-144", "8.265", BETA, "right"), (82, kr, "krypton-89", "8.615", TEAL, "center")):
        x, y = p.at(m, e)
        words(c, x, y - 0.42, s, color=col, pos=pos)
        words(c, x, y - 0.84, v, color=col, pos=pos)


@figure("p10-11-slow-guest-loud-party", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A scale of energy with steps of a factor of ten, from a thousandth of an electronvolt to a thousand million. Marked are: a slow neutron at 0.025 eV, a chemical bond at about 4 eV, what is set free when the neutron joins at 6.5 million eV, and the two pieces at 170 million eV. A long bracket between the first and the last says: seven thousand million times.")
def guest(c):
    """P10, Chapter 11, fig:spt-slow-guest."""
    page(c, FULL, 2.45)
    x0, x1, y = 0.9, 12.3, 2.65

    def at(e):
        return x0 + (math.log10(e) + 3) / 12 * (x1 - x0)

    c.segment((x0, y), (x1, y), width=1.0)
    for k in range(-3, 10):
        u = at(10.0**k)
        c.segment((u, y - 0.09), (u, y + 0.09), width=0.8)
    for k, s in ((-3, "0.001"), (0, "1"), (3, "1000"), (6, "a million"), (9, "1000 million")):
        words(c, at(10.0**k), y - 0.4, s, size=FINE)
    words(c, W / 2, 1.6, "energy in eV, each mark ten times the one before")
    ball(c, at(0.025), y + 0.72, 0.13, False)
    words(c, at(0.025), y + 1.55, "motion of a")
    words(c, at(0.025), y + 1.1, "slow neutron")
    way(c, (at(0.025), y + 0.5), (at(0.025), y + 0.1), width=0.9)
    for e, a, b, col in ((4, "a chemical", "bond", GREY), (6.5e6, "set free", "when it joins", TEAL), (1.7e8, "motion of", "the two pieces", RUST)):
        dx = -0.55 if e == 6.5e6 else 0.45 if e == 1.7e8 else 0
        words(c, at(e) + dx, y + 1.35, a, color=col)
        words(c, at(e) + dx, y + 0.9, b, color=col)
        way(c, (at(e) + 0.4 * dx, y + 0.62), (at(e), y + 0.1), color=col, width=0.9)
    c.brace((at(0.025), y + 1.95), (at(1.7e8), y + 1.95), "", math=False)
    words(c, (at(0.025) + at(1.7e8)) / 2, y + 2.4, "seven thousand million times")
    assert 6.7e9 < 1.7e8 / 0.025 < 7.0e9
    words(c, W / 2, 0.8, "0.025 eV comes in, about 170 million eV fly apart", color=GREY, size=FINE)


FORMS = (("motion of the two pieces", 169.1, True), ("motion of the free neutrons", 4.8, True), ("gamma rays", 7.0, True),
         ("betas of the pieces", 6.5, False), ("gamma rays of the pieces", 6.3, False), ("antineutrinos", 8.8, False))


@figure("p10-11-where-the-energy-goes", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Six level bars for the energy of one split in MeV. Full bars, at once: motion of the two pieces 169.1, motion of the free neutrons 4.8, gamma rays 7.0. Striped bars, later: betas of the pieces 6.5, gamma rays of the pieces 6.3, antineutrinos 8.8. The first bar is many times longer than all others.")
def forms(c):
    """P10, Chapter 11, fig:spt-forms."""
    page(c, FULL, 2.7)
    assert round(sum(v for _, v, _ in FORMS), 1) == 202.5
    x0, k = 4.75, 7.4 / 180
    for i, (s, v, now) in enumerate(FORMS):
        y = 5.75 - 0.72 * i - (0.25 if not now else 0)
        words(c, x0 - 0.15, y, s, pos="left")
        col = RUST if now else BETA
        rect(c, x0, y - 0.22, x0 + k * v, y + 0.22, color=col, fill=tint(col, 0.35) if now else tint(col, 0.85), width=1.0)
        if not now:
            u = x0 + 0.1
            while u < x0 + k * v:
                c.segment((u, y - 0.22), (min(u + 0.12, x0 + k * v), y + 0.22), color=col, width=0.9)
                u += 0.12
        words(c, x0 + k * v + 0.15, y, f"{v:.1f}", pos="right")
    c.segment((x0, 1.55), (x0, 6.1), width=0.9)
    words(c, 9.3, 3.95, "full: at once", color=RUST, pos="right")
    words(c, 9.3, 2.75, "striped: later, from", color=BETA, pos="right")
    words(c, 9.3, 2.3, "the decays of the pieces", color=BETA, pos="right")
    words(c, W / 2, 0.75, "MeV for one split, together 202.5")


@figure("p10-11-gram-and-coal", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Left, under a magnifying glass, a single small grain of metal, 1 gram, 4 millimetres. In the middle an equals sign with the words: the same heat, on paper. Right, a heap of coal of 2.4 tonnes that reaches to the chest of a person who stands beside it.")
def coal(c):
    """P10, Chapter 11, fig:spt-gram-coal. The heap: 2400 kg with 800 kg in a cubic metre are 3 m3, a cone 1.3 m high with a radius of 1.48 m. One metre is 1.55 cm."""
    page(c, FULL, 1.95)
    base, m = 1.35, 1.75
    high = 1.25
    r = math.sqrt(3 * 3.0 / math.pi / high)
    rng = np.random.default_rng(5)
    x = 8.6
    c.segment((5.9, base), (13.1, base), color=GREY, width=1.0)
    pts = []
    size = 0.17
    for j in range(16):
        y = j * size * 0.86
        half = (1 - y / (high * m)) * r * m
        if half <= 0:
            break
        n = int(2 * half / size)
        for i in range(n):
            pts.append((x - half + (i + 0.5) * 2 * half / n + rng.uniform(-0.03, 0.03), base + size / 2 + y + rng.uniform(-0.02, 0.02)))
    for u, v in reversed(pts):
        t = rng.uniform(0, 1.2)
        k = int(rng.integers(5, 8))
        q = size * rng.uniform(0.52, 0.72)
        c.polygon([(u + q * math.cos(t + 2 * math.pi * i / k), max(base, v + q * math.sin(t + 2 * math.pi * i / k))) for i in range(k)], fill=str(rng.choice(["#374151", "#4B5563", "#2B323C"])), color="#111827", width=0.4)
    person(c, 12.35, base, 1.7 * m, colour="#7A8594")
    words(c, x, 0.85, "2.4 tonnes of coal")
    words(c, 12.35, 0.85, "1.7 m", size=FINE)
    c.circle((2.0, 3.2), 1.15, color=INK, fill="#F8FAFC", width=1.8, layer=FILL)
    c.segment((2.82, 2.38), (3.55, 1.65), color=INK, width=4.0)
    c.polygon([(1.72, 3.02), (1.95, 2.88), (2.27, 2.98), (2.33, 3.27), (2.12, 3.48), (1.8, 3.42)], fill="#9CA3AF", color=INK, width=1.0, layer=MARK)
    words(c, 2.0, 2.6, "4 mm", size=FINE)
    words(c, 1.75, 0.85, "1 gram of uranium-235")
    words(c, 4.8, 3.9, "the same heat,")
    words(c, 4.8, 3.45, "on paper")
    for v in (2.95, 2.78):
        c.segment((4.5, v), (5.1, v), width=2.0)


@figure("p10-11-check-count-the-neutrons", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three rows. Each begins with uranium-235 and one neutron and an arrow. Row 1: barium-141, krypton-92 and an empty box for the number of free neutrons. Row 2: strontium-94, an empty box for a piece, and 2 free neutrons. Row 3: iodine-137, an empty box for a piece, and 3 free neutrons.")
def count(c):
    """P10, Chapter 11, fig:spt-check-neutrons."""
    page(c, FULL, 2.7)
    rows = (((56, 141), (36, 92), None), ((38, 94), None, 2), ((53, 137), None, 3))
    assert 236 - 141 - 92 == 3 and 236 - 94 - 2 == 140 and 236 - 137 - 3 == 96

    def disc(x, y, z, m, r):
        c.circle((x, y), r, color=INK, fill=tint(SKIN, 0.86), width=1.0, layer=FILL)
        words(c, x, y + 0.17, name(z, m))
        words(c, x, y - 0.24, f"{z} protons", size="scriptsize")

    for i, (a, b, k) in enumerate(rows):
        y = 5.8 - 2.1 * i
        words(c, 0.45, y, f"{i + 1}")
        disc(1.85, y, 92, 235, 0.92)
        words(c, 3.0, y, "+")
        ball(c, 3.4, y, 0.14, False)
        way(c, (3.8, y), (4.75, y), width=1.5)
        disc(5.95, y, *a, 0.92)
        words(c, 7.12, y, "+")
        if b:
            disc(8.3, y, *b, 0.92)
        else:
            c.circle((8.3, y), 0.92, color=BAD, width=1.3, dash="dashed")
            words(c, 8.3, y, "?", size="large", color=BAD)
        words(c, 9.47, y, "+")
        if k:
            for j in range(k):
                ball(c, 9.95 + 0.42 * j, y, 0.14, False)
        else:
            c.rounded_rect(9.75, y - 0.36, 11.05, y + 0.36, 0.1, color=BAD, width=1.3, dash="dashed")
            words(c, 10.4, y, "?", size="large", color=BAD)
        words(c, 11.25, y, "free neutrons", pos="right", size=FINE)

