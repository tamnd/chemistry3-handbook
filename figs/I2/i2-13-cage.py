"""I2, Chapter 13, Section 4: gadolinium. fig:wrk-mri, fig:wrk-cage, fig:wrk-water-changes, fig:wrk-free-from-k, fig:wrk-map, fig:wrk-later."""

import math

from _i2 import STRUT, page
from _i2_10 import Frame, ten
from _i2_12 import DAY, YEAR
from _i2_13 import CAGE, CAGE_BONDS, CAGE_HANDS, CAGES, LATER, free
from _i2_13_draw import ATOM, CHAIN, EDGE, RING, SEA, WATER_HUE, crystal, curl, disc, turned, water

from chb.figlib import FULL, figure, photo, tint

OVER = 3                                # the layer over a photograph
COPPER = "#7C2D12"


@figure("i2-13-picture-with-and-without", size=(FULL, 3.55), aspect="auto", kind="photograph",
        alt="Two grey pictures of the same head from a scanner, side by side. On the left the brain has nearly one grey everywhere. On the right, on one side of the "
            "brain, a patch as large as a plum shines nearly white.")
def scan(c):
    page(c, FULL, 3.55)
    p = photo.read("photos/head-scan-contrast")
    wide = 12.6
    high = wide * p.height / p.width
    assert high < 8.0
    x0, top = 0.43, 8.1
    photo.show(c, p, wide, at=(x0, top), bar=False, credit=False)
    at = lambda u, v: (x0 + wide * u, top - high * v)
    for x, words in ((0.25, "without"), (0.75, "with a contrast agent")):
        c.text((x0 + wide * x, 8.6), STRUT + rf"\textbf{{{words}}}", gap=0)
    for u, v in ((0.375, 0.375), (0.872, 0.36)):
        q = at(u, v)
        n = 40
        c.path([(q[0] + 0.82 * math.cos(2 * math.pi * k / n), q[1] + 0.66 * math.sin(2 * math.pi * k / n)) for k in range(n + 1)], color="#FDE047", width=1.6,
               dash="dashed", layer=OVER)


@figure("i2-13-seven-spins-and-one-water", size=(FULL, 3.0), aspect="auto", kind="molecule-3d",
        alt="A gadolinium ion with nine neighbours. Below it four nitrogen atoms of a ring, above them four oxygen atoms at the ends of four arms, and on top one "
            "molecule of water, drawn in another colour. Nitrogen at 265 to 268 pm, oxygen at 236 to 238 pm, water at 246 pm.")
def cage(c):
    page(c, FULL, 3.0)
    up = [CAGE["OW1"][j] for j in range(3)]
    atoms = turned(CAGE, up, (0.3, 1.0, 0.2))
    spot = crystal(c, (4.25, 3.75), "Gd", atoms, CAGE_BONDS, CAGE_HANDS, 145, 12, 0.0098, r=0.22, rm=0.4, hue={"OW1": WATER_HUE})
    lengths = lambda kind: [v for k, v in CAGE_HANDS.items() if k[0] == kind and k != "OW1"]
    assert (min(lengths("N")), max(lengths("N"))) == (265, 268) and (min(lengths("O")), max(lengths("O"))) == (236, 238) and CAGE_HANDS["OW1"] == 246
    for y, hue, one, two, aim in ((6.3, WATER_HUE, "one water", "246 pm", "OW1"), (4.5, ATOM["O"], "four oxygens of the arms", "236 to 238 pm", "arm"),
                                  (2.4, ATOM["N"], "four nitrogens of the ring", "265 to 268 pm", "ring")):
        if aim == "OW1":
            p = spot["OW1"]
        else:
            p = max((spot[k] for k in CAGE_HANDS if k != "OW1" and k[0] == ("O" if aim == "arm" else "N")), key=lambda q: q[0])
        c.segment((9.0, y), (p[0] + 0.26, p[1]), color="mutedtext", width=0.8, dash="dashed")
        c.text((9.15, y + 0.2), STRUT + rf"\textbf{{{one}}}", pos="right", gap=0, color=hue)
        c.text((9.15, y - 0.26), STRUT + two, pos="right", gap=0, color=hue)
    c.text((9.15, 0.7), STRUT + "without hydrogen atoms", pos="right", gap=0, color="mutedtext")


@figure("i2-13-water-comes-and-goes", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Three pictures of the same gadolinium in its cage, 108 nanoseconds apart. In each, another molecule of water sits in the open place, and the one before "
            "swims away.")
def comes(c):
    page(c, FULL, 2.1)
    for j, (inside, gone, coming) in enumerate((("a", "", "b"), ("b", "a", "c"), ("c", "b", "d"))):
        x = 2.35 + 4.4 * j
        c.rounded_rect(x - 1.95, 0.95, x + 1.95, 4.95, 0.15, fill=SEA, color="light", width=1.0)
        # the ligand: a bowl round the ion, open above
        a = [math.radians(140 + 260 * k / 40) for k in range(41)]
        c.path([(x + 0.8 * math.cos(t), 2.35 + 0.8 * math.sin(t)) for t in a], color="#1D4ED8", width=5.0)
        disc(c, (x, 2.35), "Gd", 0.42)
        water(c, (x, 3.1), 0.24, word=inside)
        if gone:
            water(c, (x + 1.35, 4.1), 0.24, word=gone)
            curl(c, (x + 0.35, 3.2), (x + 1.25, 3.78), -0.12, hue=WATER_HUE, width=1.1)
        water(c, (x - 1.3, 4.35), 0.24, word=coming)
        for u, v in ((-1.5, 1.4), (1.5, 1.35), (0.15, 4.45), (-1.5, 2.9), (1.55, 2.7)):
            water(c, (x + u, v), 0.17, hue="#94A3B8", word="")
        if j:
            c.arrow((x - 2.75, 0.55), (x - 1.65, 0.55), color="ink", width=1.0)
            c.text((x - 2.2, 0.2), STRUT + "108 ns", gap=0)
    c.text((2.35, 0.4), STRUT + "small discs: water", gap=0, color="mutedtext")


@figure("i2-13-free-metal-from-k", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A straight line that falls from the upper left to the lower right. Below log K from 16 to 26, on the left the free gadolinium in powers of ten. Points at "
            "16.85, 22.46 and 24.7. A small stair shows two steps to the right for one step down.")
def fall(c):
    page(c, FULL, 2.75)
    f = Frame(c, 1.6, 1.25, 12.9, 6.2, (16, 26), (-15, -9))
    f.axes((16, 18, 20, 22, 24, 26), (-15, -13, -11, -9), r"log \textit{K}", "free gadolinium, mol/L", yl=[ten(k) for k in (-15, -13, -11, -9)])
    line = lambda k: math.log10(free(k))
    assert all(abs(line(k) + 0.5 * k + 1.5) < 1e-3 for k in (16.85, 22.46, 24.7))
    f.curve(line, 16, 26, color="ink", width=1.8)
    for k, word in ((CAGES["C2"][0], "1.2"), (CAGES["C1"][0], "1.9"), (CAGES["R1"][0], "1.4")):
        p = f.at(k, line(k))
        c.circle(p, 0.12, fill=RING if k == 24.7 else CHAIN, color="ink", width=0.8)
        power = math.floor(line(k))
        assert abs(free(k) / 10**power - float(word)) < 0.06
        c.label((p[0] + 0.12, p[1] + 0.32), rf"{word} \times 10^{{{power}}}", pos="right", gap=0, size="footnotesize", tick=True)
    a, b, d = f.at(18, line(18)), f.at(20, line(18)), f.at(20, line(20))
    a, b, d = ((p[0], p[1] - 0.0) for p in (f.at(18, line(18)), f.at(18, line(20)), f.at(20, line(20))))
    c.segment(a, b, color="mutedtext", width=1.0, dash="dashed")
    c.segment(b, d, color="mutedtext", width=1.0, dash="dashed")
    c.text((a[0] - 0.12, (a[1] + b[1]) / 2), STRUT + "1 down", pos="left", gap=0, color="mutedtext", halo=True)
    c.text(((b[0] + d[0]) / 2, b[1] - 0.25), STRUT + "2 to the right", gap=0, color="mutedtext")


@figure("i2-13-strong-and-slow-map", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="A map. To the right log K from 16 to 26, up the half-life from a millisecond to a thousand years. Four red squares C1 to C4 lie at the bottom, between 8 "
            "milliseconds and 5 seconds. Three green discs R1 to R3 lie at the top, at 36 to 65 years. Both kinds reach from about 22 to 24 in log K.")
def map_(c):
    page(c, FULL, 3.4)
    f = Frame(c, 2.15, 1.25, 12.9, 7.9, (16, 26), (-3, 10.5))
    times = (("1 ms", 1e-3), ("1 s", 1.0), ("1 hour", 3600.0), ("1 day", DAY), ("1 year", YEAR), ("100 years", 100 * YEAR))
    f.axes((16, 18, 20, 22, 24, 26), [math.log10(t) for _, t in times], r"log \textit{K}", "half-life", yl=[rf"\text{{{w}}}" for w, _ in times])
    spread = {"R1": (0.3, 0.1), "R2": (0.02, -0.42), "R3": (0.3, 0.1), "C1": (0.3, 0.0), "C2": (0.3, 0.0), "C3": (-0.3, 0.3), "C4": (0.3, 0.15)}
    for name, (k, half, _, sign) in CAGES.items():
        p = f.at(k, math.log10(half))
        hue = RING if name[0] == "R" else CHAIN
        if name[0] == "R":
            c.circle(p, 0.15, fill=tint(hue, 0.5), color=hue, width=1.4)
        else:
            c.rounded_rect(p[0] - 0.14, p[1] - 0.14, p[0] + 0.14, p[1] + 0.14, 0.02, fill=tint(hue, 0.5), color=hue, width=1.4)
            if sign == "<":
                c.arrow((p[0], p[1] - 0.16), (p[0], p[1] - 0.75), color=hue, width=1.1)
        u, v = spread[name]
        c.text((p[0] + u, p[1] + v), STRUT + rf"\textbf{{{name}}}", pos="right" if u > 0.1 else ("left" if u < 0 else "center"), gap=0, color=hue)
    c.text((f.x(16.3), f.y(8.55)), STRUT + "closed ligands (R, ring), at pH 5.3", pos="right", gap=0, color=RING, halo=True)
    c.text((f.x(16.3), f.y(2.0)), STRUT + "open ligands (C, chain), in acid of pH 1", pos="right", gap=0, color=CHAIN, halo=True)
    c.text((f.x(23.65), f.y(-1.2)), STRUT + "arrow: shorter", pos="right", gap=0, color="mutedtext")


@figure("i2-13-what-was-found-later", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="A line of years from 1985 to 2020 with five marks: 1988 first approval, 2000 a new illness is described, 2006 linked to gadolinium, 2014 signs of it in the "
            "brain, 2017 Europe suspends some and the United States ask for a leaflet.")
def later(c):
    page(c, FULL, 1.95)
    lo, hi = 1985, 2020
    x = lambda y: 0.7 + (y - lo) / (hi - lo) * 12.0
    c.segment((x(lo), 2.3), (x(hi), 2.3), color="ink", width=1.4)
    for y in range(lo, hi + 1, 5):
        c.segment((x(y), 2.3), (x(y), 2.2), color="ink", width=0.9)
    words = {1988: (("first", "approval"), 1), 2000: (("a new illness", "is described"), 1), 2006: (("linked to", "gadolinium"), -1),
             2014: (("signs of it", "in the brain"), 1), 2017: (("some suspended,", "a leaflet asked for"), -1)}
    assert [y for y, _ in LATER] == sorted(words)
    for y, (two, side) in words.items():
        far = 2.3 + side * 0.75
        c.segment((x(y), 2.3), (x(y), far), color=EDGE, width=1.0)
        c.circle((x(y), 2.3), 0.12, fill="#BE123C" if y in (2000, 2006) else "#CBD5E1", color="ink", width=1.0)
        rows = (far + 1.2, far + 0.7, far + 0.25) if side > 0 else (far - 0.25, far - 0.7, far - 1.15)
        at = x(y) if y != 2017 else x(y) - 0.45
        c.text((at, rows[0]), STRUT + rf"\textbf{{{y}}}", gap=0)
        c.text((at, rows[1]), STRUT + two[0], gap=0)
        c.text((at, rows[2]), STRUT + two[1], gap=0)
