"""I1, Chapter 12, Section 5: where the noble gases come from, where they go, and what they are good for."""

import math

import numpy as np
from _i1_12 import GOLD, MARK, PUSH, TONE, WRONG, ball, card, disc, page, say

from chb.figlib import FULL, figure, tint

R, T = 8.314462618, 1000.0                              # J/(K mol), K: the high air of the chapter
MASS = {"He": 4.0026e-3, "Ar": 39.95e-3}                # kg/mol
SKY, GROUND, ROCK = "#E3EEF9", "#D9C9AE", "#B9A88C"


def blob(x, y, rx, ry, seed, n=11, k=0.16):
    """A grain with an uneven edge."""
    rng = np.random.default_rng(seed)
    return [(x + rx * (1 + k * (rng.random() - 0.5)) * math.cos(a), y + ry * (1 + k * (rng.random() - 0.5)) * math.sin(a))
            for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def dots(c, x0, x1, y0, y1, n, seed, tone, r=0.08):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        c.circle((x0 + (x1 - x0) * rng.random(), y0 + (y1 - y0) * rng.random()), r, fill=tone, color="ink", width=0.4)


@figure("i1-12-argon-out-of-potassium", size=(FULL, 2.4), kind="story",
        alt="Three pictures. One: a potassium ion sits in a mineral among oxygen atoms. Two: at the same place there is an argon atom "
            "with nothing that holds it. Three: the rock breaks, and argon atoms go up into the sky.")
def out_of_potassium(c):
    page(c, FULL, 2.4)
    for i, words in enumerate(("potassium-40 in a mineral", "argon-40 in its place", "the rock breaks or melts")):
        x0 = 0.25 + 4.5 * i
        card(c, x0, 0.95, x0 + 3.95, 5.85, fill="#F4EEE2" if i < 2 else SKY, color="muted")
        c.text((x0 + 1.97, 0.5), words, size="footnotesize")
        if i < 2:
            c.arrow((x0 + 4.0, 3.4), (x0 + 4.45, 3.4), width=2.0)
    for i in (0, 1):
        x, y = 2.22 + 4.5 * i, 3.4
        for a in range(0, 360, 60):
            u, v = x + 1.4 * math.cos(math.radians(a + 30)), y + 1.4 * math.sin(math.radians(a + 30))
            if i == 0:
                c.segment((x, y), (u, v), color="muted", dash="dashed", width=1.0)
            ball(c, u, v, "O", 0.4)
        if i == 0:
            ball(c, x, y, "K", 0.62, charge=1)
        else:
            ball(c, x, y, "Ar", 0.62)
            c.text((x, 1.28), "nothing holds it", size="scriptsize", color=TONE["Ar"])
    x = 9.25
    for pts in ([(0.15, 1.05), (1.75, 1.05), (1.5, 1.7), (1.8, 2.2), (1.35, 2.75), (0.15, 2.5)],
                [(2.3, 1.05), (3.8, 1.05), (3.8, 2.7), (2.6, 2.9), (2.15, 2.3), (2.45, 1.75)]):
        c.polygon([(x + u, v) for u, v in pts], fill=ROCK, color="ink", width=1.0)
    for u, v in ((2.0, 1.9), (1.95, 3.2), (1.1, 4.1), (2.7, 4.6), (1.75, 5.25)):
        ball(c, x + u, v, "Ar", 0.27, show="none")
    c.arrow((x + 1.95, 3.6), (x + 1.95, 4.75), color=TONE["Ar"], width=1.6)
    c.text((x + 3.8, 3.55), "argon", pos="left", gap=0, size="footnotesize", color=TONE["Ar"])


@figure("i1-12-where-helium-comes-from", size=(FULL, 2.4), kind="story",
        alt="Four pictures in a row. A grain of rock with uranium sends out alpha particles. A gas field under a dome of tight rock "
            "holds helium with natural gas. A hospital magnet uses liquid helium. A helium atom leaves the Earth for space.")
def where_from(c):
    page(c, FULL, 2.4)
    names = (("a grain of rock", "billions of years"), ("a gas field", "millions of years"), ("a magnet", "years"), ("the sky", "for good"))
    for i, (a, b) in enumerate(names):
        x0 = 0.2 + 3.32 * i
        fill = ("#F4EEE2", GROUND, "#F5F6F8", "#1E293B")[i]
        card(c, x0, 1.4, x0 + 2.95, 5.85, fill=fill, color="muted")
        c.text((x0 + 1.47, 0.95), a, size="footnotesize")
        c.text((x0 + 1.47, 0.45), b, size="footnotesize", color="muted")
        if i < 3:
            c.arrow((x0 + 2.98, 3.6), (x0 + 3.32, 3.6), width=2.0)
    he = TONE["He"]
    c.polygon(blob(1.67, 3.6, 1.05, 1.3, 3), fill=ROCK, color="ink", width=1.0)
    c.circle((1.55, 3.5), 0.42, fill="#8FA58A", color="ink", width=0.8)
    c.text((1.55, 3.5), "U", size="footnotesize")
    for a in (35, 150, 280):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        p = np.array([1.55, 3.5])
        c.arrow(tuple(p + 0.5 * u), tuple(p + 0.95 * u), color=he, width=1.3)
        c.circle(tuple(p + 1.13 * u), 0.13, fill=he, width=0.5)
    c.text((1.67, 5.45), "alpha particles", size="scriptsize", color=he)
    x = 3.52
    dome = [(x + 2.95 * t, 2.6 + 1.75 * math.sin(math.pi * t) ** 2) for t in np.linspace(0, 1, 40)]
    c.polygon([*dome, (x + 2.95, 1.45), (x, 1.45)], fill="#EADFCB", color=None)
    gas = [p for p in dome if p[1] > 3.35]
    c.polygon(gas, fill="#FDE9C4", color="muted", width=0.6)
    c.path(dome, color="ink", width=2.6)
    c.polygon([(x, 5.25), (x + 2.95, 5.25), (x + 2.95, 5.8), (x, 5.8)], fill=SKY, color=None)
    c.segment((x + 1.47, 5.7), (x + 1.47, 3.95), width=2.0)
    dots(c, x + 1.15, x + 1.8, 3.45, 3.85, 6, 5, he)
    c.text((x + 0.06, 4.75), "tight", pos="right", gap=0, size="scriptsize")
    c.text((x + 0.06, 4.35), "rock", pos="right", gap=0, size="scriptsize")
    x = 6.84
    c.circle((x + 1.47, 3.7), 1.2, fill="#D7DBE0", color="ink", width=1.2)
    c.circle((x + 1.47, 3.7), 0.98, fill=tint(he, 0.7), color=he, width=0.8)
    c.circle((x + 1.47, 3.7), 0.62, fill="white", color="ink", width=1.0)
    c.polygon([(x + 0.95, 1.75), (x + 1.99, 1.75), (x + 1.75, 2.55), (x + 1.19, 2.55)], fill="#AEB6BF", width=0.9)
    c.text((x + 1.47, 5.35), "liquid helium, 4 K", size="scriptsize", color=he)
    x = 10.16
    c.polygon([(x + 0.05, 1.45), *[(x + 0.05 + 2.85 * t, 1.95 + 0.45 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 30)], (x + 2.9, 1.45)],
              fill="#3B82F6", color="light", width=0.8)
    for u, v in ((0.5, 4.9), (2.4, 5.3), (0.8, 3.3), (2.5, 3.6), (1.9, 4.5), (1.1, 5.5)):
        c.circle((x + u, v), 0.035, fill="white", color=None)
    c.circle((x + 1.1, 3.0), 0.15, fill=he, color="white", width=0.6)
    c.arrow((x + 1.2, 3.15), (x + 2.05, 5.0), color="#FBBF24", width=1.8)


def share(v, s):
    """The share of the atoms of a gas that are faster than v (m/s) at T, from Maxwell's formula."""
    x = v / math.sqrt(2 * R * T / MASS[s])
    return math.erfc(x) + 2 * x / math.sqrt(math.pi) * math.exp(-x * x)


@figure("i1-12-helium-leaves", size=(FULL, 3.0), kind="graph",
        alt="The share of atoms faster than a speed, at 1000 kelvin, on a scale with steps of a factor of 100. The curve of argon "
            "falls at once and leaves the picture near 4 kilometres per second. The curve of helium falls slowly and is near one in two "
            "million million at 11.2 kilometres per second, the speed that leaves the Earth.")
def leaves(c):
    page(c, FULL, 3.0)
    assert 5.0e-13 < share(11186, "He") < 5.4e-13 and share(5000, "Ar") < 1e-20
    X = lambda v: 2.5 + 0.8 * v                                                                     # noqa: E731
    Y = lambda e: 6.8 + 0.36 * e                                                                    # noqa: E731
    c.arrow((X(0), Y(-16)), (X(12.9), Y(-16)), width=1.1)
    c.arrow((X(0), Y(-16)), (X(0), 7.2), width=1.1)
    for v in range(0, 13, 2):
        c.segment((X(v), Y(-16)), (X(v), Y(-16) - 0.1), width=0.9)
        c.text((X(v), Y(-16) - 0.1), str(v), pos="below", gap=1, size="footnotesize")
    for e in range(0, -17, -4):
        c.segment((X(0) - 0.1, Y(e)), (X(12.6), Y(e)), color="light", width=0.6)
        c.label((X(0) - 0.12, Y(e)), "1" if e == 0 else f"10^{{{e}}}", pos="left", gap=1, size="footnotesize")
    for e in range(-2, -17, -2):
        c.segment((X(0) - 0.06, Y(e)), (X(0), Y(e)), width=0.7)
    for s in ("He", "Ar"):
        pts = [(X(v / 1000), Y(math.log10(share(v, s)))) for v in range(0, 12700, 50) if share(v, s) > 1.2e-16]
        c.curve(pts, color=TONE[s], width=2.2)
    c.segment((X(11.186), Y(-16)), (X(11.186), Y(0.4)), color=WRONG, dash="dashed", width=1.3)
    c.text((X(11.186) - 0.1, Y(-1.1)), "leaves the Earth: 11.2", pos="left", gap=0, size="footnotesize", color=WRONG)
    p = (X(11.186), Y(math.log10(share(11186, "He"))))
    c.circle(p, 0.12, fill=WRONG, color="ink", width=0.6)
    say(c, X(5.2), Y(-13.6), ("about one helium atom", "in two million million"))
    c.arrow((X(9.7), Y(-13.3)), (p[0] - 0.2, p[1] - 0.08), width=0.9)
    c.text((X(6.6), Y(-3.3)), "helium", pos="right", gap=0, size="small", color=TONE["He"])
    c.text((X(3.75), Y(-10.6)), "argon", pos="right", gap=0, size="small", color=TONE["Ar"])
    c.text((X(6.3), 0.25), "speed (km/s)", size="footnotesize")
    say(c, 0.2, 4.2, ("share of", "the atoms", "that are", "faster"))


@figure("i1-12-gases-at-work", size=(FULL, 2.6), kind="drawing",
        alt="Four drawn jobs. A lamp tube glows red with neon. A window has two panes with argon or krypton between them. A hospital "
            "magnet is a ring filled with liquid helium. A welding torch blows argon over a bright melt of metal.")
def at_work(c):
    page(c, FULL, 2.6)
    names = (("give light", "neon, xenon"), ("carry little heat", "argon, krypton"), ("be the coldest liquid", "helium"), ("keep others away", "argon"))
    for i, (a, b) in enumerate(names):
        x0 = 0.2 + 3.32 * i
        card(c, x0, 1.45, x0 + 3.05, 6.35, fill=("#1E293B", "#F5F6F8", "#F5F6F8", "#F1F5F9")[i], color="muted")
        c.text((x0 + 1.52, 1.0), a, size="footnotesize")
        c.text((x0 + 1.52, 0.5), b, size="footnotesize", color=MARK)
    tube = [(0.8, 2.5), (0.8, 4.9), (1.25, 5.5), (1.72, 4.9), (1.72, 3.2), (2.15, 2.6), (2.65, 3.2), (2.65, 5.4)]
    c.path(tube, smooth=True, color="#7F1D1D", width=9.0)
    c.path(tube, smooth=True, color="#F87171", width=5.0)
    c.path(tube, smooth=True, color="#FEE2E2", width=1.4)
    for p in (tube[0], tube[-1]):
        s = -1 if p[1] < 3 else 1
        c.segment(p, (p[0], p[1] + 0.45 * s), color="#CBD5E1", width=2.2)
    x = 3.52
    for u in (0.75, 1.95):
        c.polygon([(x + u, 1.9), (x + u + 0.28, 1.9), (x + u + 0.28, 5.9), (x + u, 5.9)], fill="#CFE4F2", color="ink", width=0.9)
    for v in (1.75, 5.75):
        c.polygon([(x + 0.6, v), (x + 2.38, v), (x + 2.38, v + 0.3), (x + 0.6, v + 0.3)], fill="#8B6F4E", color="ink", width=0.9)
    dots(c, x + 1.18, x + 1.8, 2.3, 5.5, 13, 8, TONE["Ar"], r=0.09)
    c.arrow((x + 0.12, 3.9), (x + 0.66, 3.9), color=WRONG, width=2.2)
    c.arrow((x + 2.35, 3.9), (x + 2.85, 3.9), color=WRONG, width=0.8)
    c.text((x + 0.35, 4.05), "heat", pos="above", gap=2, size="scriptsize", color=WRONG)
    x = 6.84
    c.circle((x + 1.52, 4.1), 1.35, fill="#D7DBE0", color="ink", width=1.2)
    c.circle((x + 1.52, 4.1), 1.12, fill=tint(TONE["He"], 0.7), color=TONE["He"], width=0.8)
    c.circle((x + 1.52, 4.1), 0.72, fill="#1F2937", color="ink", width=1.0)
    c.polygon([(x + 0.9, 3.72), (x + 2.14, 3.72), (x + 2.14, 3.84), (x + 0.9, 3.84)], fill="#93C5FD", width=0.6)
    c.circle((x + 1.52, 4.05), 0.2, fill="#F1C9A5", color="ink", width=0.7)
    c.polygon([(x + 0.95, 1.9), (x + 2.09, 1.9), (x + 1.9, 2.85), (x + 1.14, 2.85)], fill="#AEB6BF", width=0.9)
    x = 10.16
    c.polygon([(x + 0.15, 1.75), (x + 2.9, 1.75), (x + 2.9, 2.45), (x + 0.15, 2.45)], fill="#94A3B8", width=1.0)
    c.polygon([(x + 0.55, 2.5), (x + 2.5, 2.5), (x + 1.95, 4.0), (x + 1.1, 4.0)], fill=tint(TONE["Ar"], 0.75), color=None)
    dots(c, x + 0.85, x + 2.2, 2.65, 3.2, 9, 4, TONE["Ar"], r=0.08)
    c.polygon([(x + 1.05, 4.0), (x + 2.0, 4.0), (x + 1.85, 5.6), (x + 1.2, 5.6)], fill="#D97706", width=1.0)
    c.polygon([(x + 1.2, 5.6), (x + 1.85, 5.6), (x + 1.85, 6.2), (x + 1.2, 6.2)], fill="#334155", width=1.0)
    c.segment((x + 1.52, 4.0), (x + 1.52, 3.1), width=2.4)
    c.polygon([(x + 1.52, 3.1), (x + 1.75, 2.45), (x + 1.29, 2.45)], fill="#FEF9C3", color=GOLD, width=0.8)
    c.polygon(disc(x + 1.52, 2.45, 0.38, 180, 360, 20), fill="#FDBA74", color="ink", width=0.7)


@figure("i1-12-radon-in-a-house", size=(FULL, 2.8), kind="drawing",
        alt="A house cut open. Dots of radon rise in the soil and come through a crack in the floor and a gap at a pipe into the "
            "cellar. A small test box stands on a shelf there.")
def radon(c):
    page(c, FULL, 2.8)
    rn = "#334155"
    c.polygon([(0.2, 0.2), (13.2, 0.2), (13.2, 3.4), (0.2, 3.4)], fill=GROUND, color=None)
    c.polygon([(0.2, 3.4), (13.2, 3.4), (13.2, 7.0), (0.2, 7.0)], fill=SKY, color=None)
    c.segment((0.2, 3.4), (13.2, 3.4), color="#7C6A4D", width=1.6)
    c.polygon([(3.2, 1.45), (8.8, 1.45), (8.8, 5.35), (3.2, 5.35)], fill="#FFFDF8", width=2.2)
    c.polygon([(2.8, 5.35), (9.2, 5.35), (6.0, 6.85)], fill="#C2714F", width=1.4)
    c.segment((3.2, 3.45), (8.8, 3.45), width=2.0)
    c.polygon([(3.2, 1.45), (8.8, 1.45), (8.8, 1.7), (3.2, 1.7)], fill="#9CA3AF", width=1.0)
    c.polygon([(3.9, 4.0), (5.0, 4.0), (5.0, 4.95), (3.9, 4.95)], fill="#CFE4F2", width=1.0)
    c.polygon([(6.4, 3.5), (7.3, 3.5), (7.3, 5.0), (6.4, 5.0)], fill="#B98B5E", width=1.0)
    c.polygon([(4.62, 1.72), (4.72, 1.6), (4.66, 1.5), (4.78, 1.4), (4.9, 1.4), (4.8, 1.52), (4.86, 1.62), (4.8, 1.72)], fill=GROUND, color=None)
    c.segment((8.0, 0.8), (8.0, 1.8), color="#64748B", width=4.0)
    c.path([(8.0, 1.8), (8.0, 2.9), (8.8, 2.9)], color="#64748B", width=4.0)
    c.polygon([(5.6, 2.35), (7.1, 2.35), (7.1, 2.25), (5.6, 2.25)], fill="#8B6F4E", width=0.8)
    c.polygon([(6.05, 2.35), (6.65, 2.35), (6.65, 2.8), (6.05, 2.8)], fill="white", color=MARK, width=1.6)
    rng = np.random.default_rng(12)
    for _ in range(46):
        x, y = 0.6 + 12.2 * rng.random(), 0.35 + 2.7 * rng.random()
        if not (3.0 < x < 9.0 and y > 1.3 or x > 9.2 and (2.2 < y < 2.9 or 0.4 < y < 1.1) or x < 2 and 1.15 < y < 1.85):
            c.circle((x, y), 0.07, fill=rn, color=None)
    for x, y in ((4.72, 2.0), (4.5, 2.35), (5.05, 2.75), (3.9, 2.95), (7.75, 2.1), (7.4, 2.95), (5.4, 1.95), (4.1, 4.6 - 0.9)):
        c.circle((x, y), 0.07, fill=rn, color=None)
    for x in (4.75, 7.72):
        c.arrow((x, 0.7), (x, 1.36 if x > 5 else 1.32), color=PUSH, width=1.6)
    c.text((9.5, 2.55), "radon from the soil", pos="right", gap=0, size="footnotesize")
    c.text((9.5, 4.7), "a test box finds it", pos="right", gap=0, size="footnotesize", color=MARK)
    c.path([(9.45, 4.7), (9.05, 4.3), (6.75, 2.65)], arrow="->", color=MARK, width=1.1)
    c.text((0.5, 1.5), "a crack", pos="right", gap=0, size="footnotesize", color=PUSH)
    c.path([(1.75, 1.45), (3.0, 1.0), (4.6, 1.0)], color=PUSH, width=0.9)
    c.text((9.5, 0.75), "a gap at a pipe", pos="right", gap=0, size="footnotesize", color=PUSH)
    c.segment((9.45, 0.75), (7.85, 0.95), color=PUSH, width=0.9)


@figure("i1-12-check-helium-balloon", size=(0.95 * FULL, 2.1), kind="drawing",
        alt="Three burst balloons in the open air, with the gas that comes out as small balls: helium, argon and carbon dioxide. "
            "A question mark stands beside each.")
def check_balloon(c):
    w = 0.95 * FULL
    page(c, w, 2.1)
    c.polygon([(0.2, 0.75), (w * 2.54 - 0.2, 0.75), (w * 2.54 - 0.2, 5.15), (0.2, 5.15)], fill=SKY, color=None)
    for i, (s, tone, name) in enumerate((("He", TONE["He"], "helium"), ("Ar", TONE["Ar"], "argon"), ("C", "#4B5563", "carbon dioxide"))):
        x, y = 2.2 + 4.2 * i, 2.75
        n = 11
        burst = [(x + (0.95 if k % 2 else 0.55) * math.cos(math.pi * k / n), y + (0.95 if k % 2 else 0.55) * math.sin(math.pi * k / n)) for k in range(2 * n)]
        c.polygon(burst, fill=tint(tone, 0.75), color=tone, width=1.4)
        c.path([(x, y - 0.6), (x + 0.1, y - 1.0), (x - 0.08, y - 1.4), (x + 0.05, y - 1.75)], smooth=True, color=tone, width=1.2)
        rng = np.random.default_rng(20 + i)
        for a in np.linspace(20, 340, 8):
            r = 1.25 + 0.45 * rng.random()
            u, v = x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))
            if s == "C":
                for d in (-0.17, 0.17):
                    ball(c, u + d, v, "O", 0.11, show="none")
                ball(c, u, v, "C", 0.12, show="none")
            else:
                ball(c, u, v, s, 0.12 if s == "He" else 0.17, show="none")
        c.text((x + 1.75, 4.65), "?", size="large", color=tone)
        c.text((x, 0.35), name, size="footnotesize")
