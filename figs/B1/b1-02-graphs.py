"""B1, Chapter 2: the graphs. Each curve is computed here, and an assert compares it with a number of the text."""
import math

import numpy as np
from _b1 import MINUS, OILY, PLUS, POLAR, PROTEIN, STRUT, page, tint
from _b1_02 import PROBE, alkane, bar, curve, graph, phenyl, reached, share
from _b1_numbers import BLOOD, BUFFER, CHAIN, COULOMB, OILY_SURFACE, R, T25, WATER_PERMITTIVITY, thermal
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

COLOURS = "real"
WET, GREY = "#2B78B0", "#6B7280"
RT = thermal()
STEP = RT * math.log(10)                                   # one factor of ten, 5.71 kJ/mol
assert round(STEP, 2) == 5.71


def coulomb(r, eps):
    """kJ/mol for one plus and one minus charge r nm apart."""
    return COULOMB / (eps * 10 * r)


def clipped(points, top, low=-9e9):
    return [p for p in points if low <= p[1] <= top]


def words(c, p, t, color="mutedtext", pos="right", gap=3):
    c.text(p, STRUT + t, pos=pos, color=color, gap=gap)


@figure("b1-02-water-weakens-charges", size=(0.95 * FULL, 2.75), kind="graph",
        alt="A graph with the size of the energy in kJ/mol from 0 to 60 against the distance of the two charges from 0.25 to 3 nm. The curve "
            "for water starts at 7 and falls at once below a grey line at 2.5, which it crosses at 0.7 nm. The curve for a permittivity of 4 "
            "falls from the top of the graph to 12 at 3 nm. The one for a permittivity of 2 is twice as high.")
def weakens(c):
    page(c, 0.95 * FULL, 2.75)
    at = graph(c, 1.3, 1.25, 9.2, 4.9, (0, 3), (0, 60), (0, 0.5, 1, 1.5, 2, 2.5, 3), (0, 10, 20, 30, 40, 50, 60),
               "distance between the two charges, nm", "size of the energy, kJ/mol", fx=lambda t: f"{t:g}")
    c.segment(at(0, RT), at(3, RT), color=GREY, width=2.2)
    assert round(coulomb(0.3, WATER_PERMITTIVITY), 1) == 5.9 and round(coulomb(0.3, 4)) == 116 and round(COULOMB / WATER_PERMITTIVITY / RT / 10, 2) == 0.71
    for eps, colour, dash, name in ((2, OILY, "solid", "inside an oil, permittivity 2"), (4, PROTEIN, "dashed", "permittivity 4"), (WATER_PERMITTIVITY, WET, "solid", "water, 78.4")):
        c.path([at(*p) for p in clipped(curve(lambda r, e=eps: coulomb(r, e), 0.25, 3, 400), 60)], color=colour, width=2.0, dash=dash)
    words(c, at(1.5, 51), "inside an oil, permittivity 2", OILY)
    words(c, at(3, coulomb(3, 4)), "permittivity 4", PROTEIN)
    words(c, at(3, coulomb(3, 78.4) + 0.2), "water, 78.4", WET, gap=3)
    words(c, at(3, RT + 3.6), "$RT$, the heat", GREY)
    x = COULOMB / WATER_PERMITTIVITY / RT / 10
    c.circle(at(x, RT), 0.09, n=24, fill=WET, color="ink", width=0.6)
    c.segment(at(x, RT + 1.6), at(x, 12.5), color=WET, width=0.9)
    words(c, at(x + 0.02, 14.6), "0.7 nm", WET, "center", 0)


LOG = {"pentane": 4.19, "hexane": 4.73, "heptane": 5.28, "octane": 5.80}
LOG_RING = {"benzene": 2.59, "toluene": 3.17, "ethylbenzene": 3.66, "propylbenzene": 4.22, "butylbenzene": 4.79, "pentylbenzene": 5.35,
            "hexylbenzene": 5.92}                          # log of the ratio at 25 °C, wasik1981, Tables 3 and 4


@figure("b1-02-transfer-against-area", size=(0.95 * FULL, 2.95), kind="graph",
        alt="A graph with the energy to bring one mole into water, 10 to 40 kJ/mol, against the surface that water can reach, 2 to 5 nm². Filled "
            "dots for pentane, hexane, heptane and octane lie on one straight line. Filled squares for benzene and six benzenes with longer tails "
            "lie on a second line below it, nearly parallel to the first.")
def transfer(c):
    page(c, 0.95 * FULL, 2.95)
    at = graph(c, 1.3, 1.25, 10.9, 5.4, (2, 5), (10, 40), (2, 2.5, 3, 3.5, 4, 4.5, 5), (10, 20, 30, 40),
               "surface that the water can reach, nm² for each molecule", "price in water, kJ/mol", fx=lambda t: f"{t:g}")
    chains = [(reached(alkane(n)[0]), STEP * v) for n, v in zip((5, 6, 7, 8), LOG.values())]
    rings = [(reached(phenyl(n)), STEP * v) for n, v in enumerate(LOG_RING.values())]
    for data, slope, colour, dash in ((chains, 9.8, OILY, "solid"), (rings, 10.3, PROTEIN, "dashed")):
        a, b = np.polyfit(*zip(*data), 1)
        assert abs(a - slope) < 0.06, a
        x0, x1 = data[0][0] - 0.12, data[-1][0] + 0.12
        c.segment(at(x0, a * x0 + b), at(x1, a * x1 + b), color=colour, width=1.5, dash=dash)
        for x, y in data:
            p = at(x, y)
            if data is chains:
                c.circle(p, 0.09, n=24, fill=colour, color=colour)
            else:
                bar(c, p[0] - 0.08, p[1] - 0.08, 0.16, 0.16, colour, colour)
    for (x, y), t in zip(chains, LOG):
        words(c, at(x, y), t, OILY, 135, 3)
    for k in (0, 1, 3, 6):
        words(c, at(*rings[k]), list(LOG_RING)[k], PROTEIN, -45, 3)
    words(c, at(3.15, 37.5), "9.8 kJ/mol for 1 nm²", OILY, "left")
    words(c, at(4.05, 17.5), "10.3 kJ/mol for 1 nm²", PROTEIN, "right")


@figure("b1-02-area-that-vanishes", size=(0.95 * FULL, 3.1), kind="graph",
        alt="A graph with the surface that is gone, from 0 to 1.2 nm², against the gap between two oily balls from 0 to 0.6 nm. From 0.6 down to "
            "0.28 nm the curve lies at zero. Then it rises in a straight line to 1.13 nm² at contact. The scale on the right says 0 to 12 kJ/mol. "
            "Three small drawings above show the balls apart with a molecule of water between them, with a gap too narrow for water, and in contact.")
def vanishes(c):
    page(c, 0.95 * FULL, 3.1)
    r = 0.5
    edge = r + PROBE

    def gone(gap):
        return 0.0 if gap >= 2 * PROBE else 2 * 2 * math.pi * edge * (edge - (2 * r + gap) / 2)
    assert round(gone(0), 2) == 1.13 and round(8 * math.pi * edge ** 2, 1) == 10.3 and gone(0.28) == 0
    x, y, w, h = 1.5, 1.25, 9.4, 3.9
    at = graph(c, x, y, w, h, (0, 0.6), (0, 1.2), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), (0, 0.4, 0.8, 1.2), "gap between the two balls, nm",
               "surface gone, nm²", fx=lambda t: f"{t:g}", fy=lambda t: f"{t:g}")
    for e in (0, 4, 8, 12):
        p = at(0.6, -e / OILY_SURFACE)
        c.segment(p, (p[0] + 0.12, p[1]), color="ink", width=0.8)
        c.text((p[0] + 0.12, p[1]), str(e), pos="right", gap=3)
    c.segment((x + w, y), (x + w, y + h), color="ink", width=1.0)
    words(c, (x + w + 0.75, y + h + 0.3), "worth, kJ/mol", pos="left", gap=0)
    c.path([at(g, gone(g)) for g in (0, 0.28, 0.6)], color=OILY, width=2.2)
    c.segment(at(0.28, 0), at(0.28, 0.6), color=WET, width=1.0, dash="dashed")
    words(c, at(0.28, 0.66), "0.28 nm: one molecule of water fits", WET, "right", 2)
    s, top = 0.95, 7.0
    for gap, mid in ((0.0, 2.4), (0.15, 5.4), (0.42, 9.0)):
        for k in (-1, 1):
            c.circle((mid + k * s * (r + gap / 2), top), s * r, fill=tint(OILY, 0.75), color=OILY, width=1.0)
        if gap > 0.28:
            c.circle((mid, top), s * PROBE, n=40, fill=tint(WET, 0.6), color=WET, width=1.0)
        words(c, (mid, top - 0.75), f"gap {gap:g}" + (" nm" if gap else ""), "mutedtext", "center", 0)


@figure("b1-02-share-curve", size=(0.95 * FULL, 2.8), kind="graph",
        alt="A graph with the share without the proton from 0 to 1 against the pH from 0 to 14. Three curves of the same S shape rise from 0 to 1. "
            "They cross one half at pH 4.76 for acetic acid, at 7.2 for phosphate and at 10.4 for lysine. A dotted line marks one half.")
def share_curve(c):
    page(c, 0.95 * FULL, 2.8)
    at = graph(c, 1.3, 1.25, 11.0, 4.6, (0, 14), (0, 1), range(0, 15, 2), (0, 0.25, 0.5, 0.75, 1), "pH", "share that has given its proton away",
               fy=lambda t: f"{t:g}")
    c.segment(at(0, 0.5), at(14, 0.5), color="ink", width=1.0, dash="dashed")
    for ka, name, colour, dash in ((BUFFER["acetic acid"], "acetic acid", MINUS, "solid"), (BUFFER["phosphate in a cell"], "phosphate", PROTEIN, "dashed"),
                                   (CHAIN["Lys"], "lysine", PLUS, "solid")):
        assert abs(share(ka + 1, ka) - 0.909) < 1e-3
        c.path([at(*p) for p in curve(lambda x, k=ka: share(x, k), 0, 14)], color=colour, width=2.0, dash=dash)
        c.circle(at(ka, 0.5), 0.09, n=24, fill=colour, color="ink", width=0.6)
        side, q, up = ("left", at(ka - 0.3, 0.5), 0.78) if name == "acetic acid" else ("right", at(ka + 0.35, 0.5), -0.34)
        c.text((q[0], q[1] + up), STRUT + name, pos=side, gap=0, color=colour, halo=True)
        c.text((q[0], q[1] + up - 0.42), STRUT + f"{ka:g}", pos=side, gap=0, color=colour, halo=True)


@figure("b1-02-with-and-without", size=(0.95 * FULL, 2.8), kind="graph",
        alt="A graph with the pH from 2 to 8 against the acid that was added, from 0 to 1 mmol. Both curves begin near pH 7.4. The one for water "
            "drops at once to 4 and ends at 3.0. The one for the buffer falls slowly to 7.2.")
def with_without(c):
    page(c, 0.95 * FULL, 2.8)
    at = graph(c, 1.3, 1.25, 9.4, 4.7, (0, 1), (2, 8), (0, 0.2, 0.4, 0.6, 0.8, 1), range(2, 9), "acid that went in, mmol for one litre", "pH",
               fx=lambda t: f"{t:g}")
    kw, start = 1e-14, 10 ** -7.4

    def water(a):                                           # charge balance: h = kw/h + a - extra, with the base that made pH 7.4
        b = a * 1e-3 - (kw / start - start)
        return -math.log10((b + math.sqrt(b * b + 4 * kw)) / 2)

    def buffer(a):
        base = 10 * share(7.4, 7.2)
        return 7.2 + math.log10((base - a) / (10 - base + a))
    assert round(water(1), 1) == 3.0 and round(water(0), 2) == 7.4 and round(buffer(1), 2) == 7.22
    xs = [*np.linspace(0, 0.01, 200), *np.linspace(0.01, 1, 200)]
    c.path([at(a, water(a)) for a in xs], color=MINUS, width=2.0)
    c.path([at(a, buffer(a)) for a in np.linspace(0, 1, 60)], color=PROTEIN, width=2.0)
    words(c, at(1, water(1)), "water, pH 3.0", MINUS)
    words(c, at(1, buffer(1)), "buffer, pH 7.2", PROTEIN)


@figure("b1-02-histidine-at-the-edge", size=(0.95 * FULL, 2.9), kind="graph",
        alt="A graph with the mean charge from minus 1 to plus 1 against the pH from 2 to 13. Lysine is at plus 1 until pH 9 and falls to 0 at "
            "pH 12. Histidine falls from plus 1 at pH 5 to 0 at pH 8. Glutamic acid falls from 0 at pH 3 to minus 1 at pH 6. A grey band from pH "
            "6.8 to 7.4 meets the slope of histidine and the flat parts of the two others.")
def histidine(c):
    page(c, 0.95 * FULL, 2.9)
    at = graph(c, 1.3, 1.25, 9.6, 5.0, (2, 13), (-1, 1), range(2, 14), (-1, -0.5, 0, 0.5, 1), "pH", "mean charge",
               fy=lambda t: f"${t:+g}$" if t else "0")
    p, q = at(6.8, -1), at(7.4, 1)
    c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="#D1D5DB", color=None, layer=BACK)
    assert round(1 - share(7.4, CHAIN["His"]), 2) == 0.12 and round(1 - share(6.8, CHAIN["His"]), 2) == 0.35
    for name, plus, colour, dash, word in (("Lys", True, PLUS, "solid", "lysine"), ("His", True, POLAR, "solid", "histidine"), ("Glu", False, MINUS, "dashed", "glutamic acid")):
        c.path([at(x, (1 - share(x, CHAIN[name])) if plus else -share(x, CHAIN[name])) for x in np.linspace(2, 13, 200)], color=colour, width=2.0, dash=dash)
        y = {"Lys": 0.0, "His": 0.0, "Glu": -1.0}[name]
    words(c, at(10.75, 0.55), "lysine", PLUS, "right", 2)
    c.text(at(3.0, 0.75), STRUT + "histidine", pos="right", color=POLAR, gap=0, halo=True)
    c.segment(at(5.0, 0.80), at(5.75, 0.87), color=POLAR, width=0.8)
    c.text(at(8.0, -0.8), STRUT + "glutamic acid", pos="right", color=MINUS, gap=0, halo=True)
    c.text((q[0], q[1] + 0.3), STRUT + "pH 6.8 to 7.4", pos="center", color="mutedtext")


@figure("b1-02-problem-titration-of-a-cell", size=(0.9 * FULL, 2.9), kind="graph",
        alt="A graph with the pH from 3 to 11 against the base added to one litre, from 0 to 35 mmol. The curve starts at pH 3, is nearly flat "
            "around 10 mmol, rises faster near 21 mmol, is flatter again near 25 mmol and rises steeply after 30 mmol.")
def titration(c):
    page(c, 0.9 * FULL, 2.9)
    at = graph(c, 1.3, 1.25, 10.2, 5.2, (0, 35), (3, 11), range(0, 36, 5), range(3, 12), "base that went in, mmol for one litre", "pH")

    def charge(ph):                                         # mmol/L of base that holds this pH
        h = 10.0 ** -ph
        return 20 * share(ph, 4.76) + 10 * share(ph, 7.2) + 1e3 * (1e-14 / h - h)
    first = charge(3.0)
    points = [(charge(p) - first, p) for p in np.linspace(3, 11, 400)]
    assert charge(6.0) - first > 19
    c.path([at(*p) for p in points if p[0] <= 35], color=PROTEIN, width=2.2)


@figure("b1-02-problem-aquarium", size=(0.85 * FULL, 2.85), kind="graph",
        alt="A graph with the share of ammonia on a scale with steps of ten, from 0.1 to 100 percent, against the pH from 6 to 10. The line rises "
            "evenly from 0.06 percent, passes 0.6 percent at pH 7 and 15 percent at pH 8.5, and bends over near 100 percent.")
def aquarium(c):
    page(c, 0.85 * FULL, 2.85)
    x, y, w, h = 1.6, 1.25, 8.9, 5.0

    def at(ph, s):
        return x + w * (ph - 6) / 4, y + h * (math.log10(s) + 1.5) / 3.5
    for t in (6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10):
        p = at(t, 10 ** -1.5)
        c.segment(p, (p[0], y + h), color="light", width=0.6)
        c.text(p, f"{t:g}", pos="below", gap=4)
    for d in (-1, 0, 1):
        for k in range(1, 10):
            p = at(6, k * 10.0 ** d)
            c.segment(p, (x + w, p[1]), color="light", width=0.9 if k == 1 else 0.4)
    for s, t in ((0.1, "0.1"), (1, "1"), (10, "10"), (100, "100")):
        c.text(at(6, s), t, pos="left", gap=4)
    c.path([(x, y + h), (x, y), (x + w, y)], color="ink", width=1.0)
    assert round(100 * share(7, 9.25), 2) == 0.56 and round(100 * share(8.5, 9.25), 1) == 15.1
    c.path([at(p, 100 * share(p, 9.25)) for p in np.linspace(6, 10, 120)], color=PROTEIN, width=2.2)
    words(c, (x + w / 2, y - 0.75), "pH", pos="center", gap=0)
    words(c, (x, y + h + 0.3), "share of ammonia, percent", gap=0)


@figure("b1-02-problem-three-curves", size=(0.9 * FULL, 3.0), kind="graph",
        alt="A graph with the energy from minus 28 to 4 kJ/mol against the distance from 0.3 to 2 nm. Curve P comes from below the frame and is "
            "still far under a dotted line at 2 nm. Curve Q runs from minus 6 to nearly 0 and crosses the dotted line at 0.7 nm. Curve R is steep "
            "at 0.34 nm, has a shallow valley at 0.38 nm and is zero from 0.8 nm on. The dotted line lies at minus 2.5.")
def three_curves(c):
    page(c, 0.9 * FULL, 3.0)
    at = graph(c, 1.4, 1.25, 10.0, 5.4, (0.2, 2), (-28, 4), (0.4, 0.8, 1.2, 1.6, 2), (-25, -20, -15, -10, -5, 0), "distance, nm", "energy, kJ/mol",
               fx=lambda t: f"{t:g}", fy=lambda t: f"${t}$", zero=True)
    c.segment(at(0.2, -RT), at(2, -RT), color=GREY, width=1.4, dash="dashed")
    well, best = 1.1885, 0.3762                             # kJ/mol and nm, patkowski2010

    def argon(r):
        q = (best / r) ** 6
        return well * (q * q - 2 * q)
    c.path([at(*p) for p in clipped(curve(lambda r: -coulomb(r, 4), 1.2, 2), 4, -28)], color=PROTEIN, width=2.0)
    c.path([at(*p) for p in curve(lambda r: -coulomb(r, WATER_PERMITTIVITY), 0.3, 2)], color=WET, width=2.0)
    c.path([at(*p) for p in clipped(curve(argon, 0.3, 2, 500), 4)], color=OILY, width=2.0)
    words(c, at(1.62, -coulomb(1.62, 4) - 1), "P", PROTEIN, -45, 2)
    words(c, at(0.3, -6.6), "Q", WET, "below", 2)
    words(c, at(0.33, 3.2), "R", OILY, "right", 4)


@figure("b1-02-lab-milk-against-water", size=(0.85 * FULL, 2.6), kind="graph",
        alt="A graph with the number of drops from 0 to 30 for three people. Open rings for the water lie at 4, 5 and 3. Open squares for the milk lie "
            "at 19, 25 and 17.")
def lab_example(c):
    page(c, 0.85 * FULL, 2.6)
    x, y, w, h = 1.3, 0.95, 7.6, 4.5
    for t in range(0, 31, 5):
        c.segment((x, y + h * t / 30), (x + w, y + h * t / 30), color="light", width=0.6)
        c.text((x, y + h * t / 30), str(t), pos="left", gap=4)
    c.path([(x, y + h), (x, y), (x + w, y)], color="ink", width=1.0)
    words(c, (x, y + h + 0.3), "drops until the colour turns, invented", gap=0)
    for k, (a, b) in enumerate(EXAMPLE):
        u = x + w * (k + 0.5) / 3
        c.segment((u, y + h * a / 30), (u, y + h * b / 30), color="muted", width=0.8)
        c.circle((u, y + h * a / 30), 0.12, n=30, fill="white", color=WET, width=1.6)
        bar(c, u - 0.12, y + h * b / 30 - 0.12, 0.24, 0.24, OILY, "white", 1.6)
        words(c, (u, y - 0.35), f"person {k + 1}", pos="center", gap=0)
    words(c, (x + w * 5 / 6 + 0.15, y + h * EXAMPLE[2][1] / 30), "milk", OILY)
    words(c, (x + w * 5 / 6 + 0.15, y + h * EXAMPLE[2][0] / 30), "water", WET)


EXAMPLE = ((4, 19), (5, 25), (3, 17))
assert BLOOD["HCO3-"] == 24 and abs(R * T25 - RT) < 1e-12
