"""P10, Chapter 5, opening and Section 5.1: two rays and what stands in their way, three views, pairs of ions, a ladder of energies, and a check."""

# names
from _p10_rys import ALPHA, BACK, BETA, FULL, GAMMA, GREY, LABEL, LEAD, LINE, MAIN, METAL, PAIR, PAPER, SAMPLE, SKIN, WATER, W, alpha, arrow, atom, bars, block, counter, dot, figure, grid, math, page, panel, plot, random, rect, says, share, slab, small, stone, tint, wave, words
# end


@figure("p10-05-opening-paper-stops-the-fast-one", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two rays from the left. Above, an alpha particle of 5.49 MeV flies into a sheet of paper and ends inside it. Below, ten photons of 0.66 MeV go through a book, a table and a hand. Six of them come out below.")
def opening(c):
    page(c, FULL, 2.7)
    h = 2.54 * 2.7
    # above: the paper
    y = h - 1.35
    words(c, 0.2, h - 0.35, r"an alpha particle, 5.49 MeV", pos="right", gap=0, colour=ALPHA)
    alpha(c, 0.6, y, 0.24)
    c.segment((0.86, y), (8.03, y), color=ALPHA, width=2.6, layer=MAIN)
    rect(c, 7.8, y - 0.85, 8.2, y + 0.85, colour=PAPER, width=0.9, fill=tint(PAPER, 0.75), layer=BACK)
    dot(c, 8.03, y, ALPHA, 0.09)
    words(c, 8.5, y, ["a sheet of paper:", "it ends inside"], pos="right", gap=0)
    # below: a book, a table, a hand
    y0, y1 = 0.75, 3.75
    words(c, 0.2, 4.25, r"ten photons, 0.66 MeV each", pos="right", gap=0, colour=GAMMA)
    slab(c, 3.0, y0, 5.0, y1, "#1F6FB8", 0.78)
    for k in range(1, 12):
        c.segment((3.0 + k * 2.0 / 12, y0 + 0.05), (3.0 + k * 2.0 / 12, y1 - 0.05), color=tint("#1F6FB8", 0.45), width=0.5, layer=BACK)
    slab(c, 5.5, y0, 6.4, y1, "#B7791F", 0.6)
    slab(c, 6.9, y0, 7.8, y1, SKIN, 0.55)
    for x, t in ((4.0, "a book"), (5.95, "a table"), (7.35, "a hand")):
        words(c, x, 0.42, t)
    ends = {1: 4.1, 4: 5.9, 6: 3.5, 9: 7.3}
    for k in range(10):
        v = y0 + 0.2 + k * (y1 - y0 - 0.4) / 9
        x = ends.get(k, 10.6)
        wave(c, 0.5, v, x, v, GAMMA, 0.045, 0.24, 1.0, tip=k not in ends)
        if k in ends:
            dot(c, x, v, GAMMA, 0.085)
    words(c, 10.9, (y0 + y1) / 2, ["six come out", "on the other side"], pos="right", gap=0)
    assert len(ends) == 4


@figure("p10-05-three-views-a-shield", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three views of a shield. Left, a stone, a grey layer and a counter. In the middle, atoms of the layer: an alpha particle stops after a few of them, one photon passes and one ends at an atom. Right, two curves of what is left at each depth: a step for alpha and a falling curve for photons.")
def views(c):
    page(c, FULL, 2.6)
    h = 2.54 * 2.6
    w = 4.35
    for k, t in enumerate(("what you see", "among the atoms", "what is left")):
        x0 = 0.05 + k * (w + 0.15)
        panel(c, x0, 0.1, x0 + w, h - 0.1, t)
    # left
    stone(c, 0.95, 2.4, 0.8)
    slab(c, 1.85, 1.7, 2.15, 4.4, LEAD, 0.55)
    counter(c, 2.42, 2.35, "12", 0.62)
    c.segment((0.3, 2.35), (4.2, 2.35), color=LINE, width=0.9)
    words(c, 0.95, 1.95, "source")
    words(c, 2.0, 1.35, "layer")
    words(c, 3.35, 1.95, "counter")
    # middle
    x0 = 4.55
    rng = random.Random(4)
    for i in range(7):
        for j in range(8):
            atom(c, x0 + 0.55 + 0.53 * i + rng.uniform(-0.05, 0.05), 0.75 + 0.6 * j + (0.3 if i % 2 else 0) + rng.uniform(-0.05, 0.05), 0.15, GREY, 0.82, 0.4)
    c.segment((x0 + 0.1, 4.55), (x0 + 1.75, 4.55), color=ALPHA, width=2.6)
    alpha(c, x0 + 1.95, 4.55, 0.2)
    wave(c, x0 + 0.1, 3.05, x0 + 4.25, 3.05, GAMMA, 0.06, 0.28, 1.2)
    wave(c, x0 + 0.1, 1.55, x0 + 2.65, 1.55, GAMMA, 0.06, 0.28, 1.2, tip=False)
    dot(c, x0 + 2.65, 1.55, GAMMA, 0.1)
    c.path([(x0 + 2.65, 1.55), (x0 + 3.0, 1.75), (x0 + 3.2, 1.65), (x0 + 3.35, 1.95), (x0 + 3.6, 1.9)], color=BETA, width=1.4)
    # right
    x0 = 9.05
    at = plot(c, (x0 + 0.85, 1.3, x0 + 4.0, 4.9), (0, 10), (0, 105), (), (0, 50, 100), "depth", "percent")
    c.path([at(0, 100), at(1.2, 100), at(1.35, 60), at(1.42, 0)], color=ALPHA, width=2.0)
    c.path([at(0.1 * k, 100 * math.exp(-0.022 * k)) for k in range(100)], color=GAMMA, width=2.0)
    words(c, *at(2.0, 88), r"$\alpha$", pos="right", colour=ALPHA)
    words(c, *at(6.2, 42), r"$\gamma$", colour=GAMMA)


@figure("p10-05-tearing-off-electrons", size=(FULL, 2.3), aspect="auto", kind="particles",
        alt="An alpha particle flies to the right through a gas of small double balls. Behind it five molecules have a plus sign, and near each of them lies a loose electron. Two molecules close to its way are only shaken. The molecules in front of it are whole.")
def tearing(c):
    page(c, FULL, 2.3)
    y = 3.0
    rng = random.Random(11)
    hit = ((1.6, 3.55), (3.1, 2.45), (4.5, 3.6), (6.0, 2.5), (7.4, 3.5))
    shaken = ((2.35, 2.2), (5.3, 3.85))

    def molecule(x, v, colour, share_, turn):
        dx, dy = 0.13 * math.cos(turn), 0.13 * math.sin(turn)
        for s in (-1, 1):
            c.circle((x + s * dx, v + s * dy), 0.17, fill=tint(colour, share_), color=colour, width=0.7)
    for x, v in hit:
        molecule(x, v, SAMPLE, 0.45, rng.uniform(0, 3))
        c.segment((x - 0.1, v), (x + 0.1, v), color="ink", width=1.4, layer=LABEL)
        c.segment((x, v - 0.1), (x, v + 0.1), color="ink", width=1.4, layer=LABEL)
        s = 1 if v > y else -1
        ex, ey = x + 0.55, v + s * 0.75
        c.path([(x + 0.12, v + s * 0.25), (ex - 0.07, ey - s * 0.12)], color=BETA, width=1.0, dash="dashed", arrow="->")
        small(c, ex, ey)
    for x, v in shaken:
        molecule(x, v, METAL, 0.55, 0.8)
        for s in (-1, 1):
            c.arc((x, v), 0.38, 90 - 90 * s - 30, 90 - 90 * s + 30, color=METAL, width=0.9)
    for x, v in ((0.6, 4.9), (2.2, 5.15), (3.6, 5.1), (5.0, 5.2), (6.6, 5.1), (8.6, 4.9), (10.0, 5.2), (11.5, 4.9), (12.8, 5.2), (0.7, 1.2), (2.4, 0.95), (4.0, 0.9), (5.4, 0.75), (7.6, 1.2), (9.0, 1.7),
                 (10.4, 1.1), (11.9, 1.6), (12.9, 0.9), (10.2, 3.65), (11.6, 2.5), (12.7, 3.5), (9.9, 2.45)):
        molecule(x, v, GREY, 0.78, rng.uniform(0, 3))
    c.segment((0.15, y), (8.6, y), color=ALPHA, width=2.8, layer=BACK)
    alpha(c, 8.8, y, 0.24)
    arrow(c, 9.1, y, 9.85, y, ALPHA, 2.0)
    words(c, 0.2, 0.25, r"with a plus sign: one electron too few; the small rings are the electrons", pos="right", gap=0)


@figure("p10-05-ladder-of-electronvolts", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A ladder of energies in steps of ten, from a hundredth of an electronvolt to ten million. Warmth 0.04, red light 1.9, a bond between two carbon atoms 3.6, a pair of ions 34, the electron of tritium 18,600, the photon of caesium 661,700 and an alpha particle of 5.49 million electronvolts.")
def ladder(c):
    page(c, FULL, 3.1)
    y0, y1 = 0.55, 7.35
    lo, hi = -2, 7

    def at(e):
        return y0 + (y1 - y0) * (math.log10(e) - lo) / (hi - lo)
    for p, t in ((-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"), (5, "100,000"), (6, "1,000,000"), (7, "10,000,000")):
        y = at(10**p)
        c.segment((2.3, y), (4.4, y), color="light", width=0.7, layer=BACK)
        words(c, 2.15, y, t, pos="left", gap=0)
    words(c, 2.5, y1 + 0.32, "energy in eV", pos="right", gap=0, colour="mutedtext")
    rungs = ((0.0385, "warmth: one molecule of air at 25 °C, in the mean", SAMPLE), (1.9, "one photon of red light", WATER), (3.6, "one bond between two carbon atoms", LINE), (PAIR, "one pair of ions in air", ALPHA),
             (18600, "the fastest electron of tritium", BETA), (661700, "a photon of caesium-137", GAMMA), (5.49e6, "an alpha particle of radon-222", ALPHA))
    for e, t, k in rungs:
        y = at(e)
        c.segment((2.5, y), (4.3, y), color=k, width=3.0)
        up = {1.9: -0.06, 3.6: 0.1}.get(e, 0)
        words(c, 4.5, y + up, t, pos="right", gap=0)
    y = at(PAIR)
    c.path([(11.9, y + 0.05), (11.9, at(5.49e6) - 0.05)], color="mutedtext", width=1.1, arrow="->")
    words(c, 11.75, at(1.4e3), "161,000 times", pos="left", gap=0, colour="mutedtext")
    assert round(5.49e6 / PAIR, -3) == 161000


@figure("p10-05-how-many-pairs", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three bars on a scale in steps of ten. The electron of tritium with 18.6 keV makes 550 pairs of ions, that of carbon-14 with 156 keV 4,600 and the alpha particle of radon-222 with 5,490 keV 161,000.")
def pairs(c):
    page(c, FULL, 2.3)
    x0, x1 = 4.6, 12.6
    rows = (("tritium, an electron", 18.6, BETA), ("carbon-14, an electron", 156, BETA), ("radon-222, an alpha particle", 5490, ALPHA))

    def at(n):
        return x0 + (x1 - x0) * (math.log10(n) - 2) / 4
    for p, t in ((2, "100"), (3, "1,000"), (4, "10,000"), (5, "100,000"), (6, "1,000,000")):
        c.segment((at(10**p), 1.05), (at(10**p), 5.35), color="light", width=0.7, layer=BACK)
        words(c, at(10**p), 0.75, t)
    words(c, (x0 + x1) / 2, 0.28, "pairs of ions in air", colour="mutedtext")
    for k, (t, e, colour) in enumerate(rows):
        y = 4.55 - 1.4 * k
        n = e * 1000 / PAIR
        rect(c, x0, y - 0.38, at(n), y + 0.38, colour=colour, width=1.0, fill=tint(colour, 0.6))
        words(c, x0 - 0.15, y, [t, f"{e:,g} keV"], pos="left", gap=0)
        shown = {0: "550", 1: "4,600", 2: "161,000"}[k]
        assert abs(float(shown.replace(",", "")) / n - 1) < 0.01
        words(c, at(n) + 0.12, y, shown, pos="right", gap=0)
    c.segment((x0, 1.05), (x0, 5.35), width=0.9)


@figure("p10-05-check-pairs-or-energy", size=(FULL, 1.0), aspect="auto", kind="drawing",
        alt="A table with two particles of 1 MeV each. The way of the alpha particle in air is 5.5 millimetres long, that of the electron 4 metres. The boxes for the pairs of ions in all are empty.")
def check(c):
    page(c, FULL, 1.0)
    grid(c, 0.1, 2.35, (3.9, 2.4, 3.3, 3.65), (("particle", "energy", "way in air", "pairs of ions, in all"), ("an alpha particle", "1 MeV", "5.5 mm", "?"), ("an electron", "1 MeV", "4 m", "?")), height=0.66)
