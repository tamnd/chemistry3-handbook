"""P10, Chapter 5, figures of the problems: two layers of water, four layers, six counts, four photons in a crystal, two energies in water, a person as a cylinder."""

import csv
import os

# names
from _p10_rys import ALPHA, BACK, BETA, COUNT, DATA, FULL, GAMMA, GREY, LABEL, LEAD, LINE, MAIN, SKIN, WATER, W, dot, edge, figure, half, line, math, page, panel, random, rect, ring, says, share, slab, tint, wave, words
# end


@figure("p10-05-problem-sixteen-centimetres", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="A beam of 1,000 photons meets two blocks of water, each 8.1 centimetres thick. Between the blocks and behind the second one there is an empty box for the number.")
def sixteen(c):
    page(c, FULL, 1.85)
    for x, k in ((3.2, "first"), (8.0, "second")):
        slab(c, x, 0.95, x + 2.6, 3.7, WATER, 0.8)
        c.path([(x, 0.65), (x + 2.6, 0.65)], arrow="<->", width=0.8)
        words(c, x + 1.3, 0.32, "8.1 cm")
        words(c, x + 1.3, 4.05, k)
    for k, (x0, x1) in enumerate(((0.3, 3.1), (5.9, 7.9), (10.7, 13.1))):
        for i in range((8, 4, 2)[k]):
            y = 2.32 + 0.3 * (i - ((8, 4, 2)[k] - 1) / 2)
            wave(c, x0, y, x1, y, GAMMA, 0.05, 0.24, 1.1)
    words(c, 1.6, 4.05, "1000 photons")
    for x in (6.9, 11.8):
        rect(c, x - 0.6, 3.55, x + 0.6, 4.25, colour=LINE, width=1.1, fill="#ffffff")
        words(c, x, 3.9, "?")


@figure("p10-05-problem-four-layers", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Four panels with a photon that meets a layer. A: 511 keV, 10 centimetres of water, half layer 7.2 centimetres. B: 662 keV, 1.0 centimetre of lead, half layer 5.5 millimetres. C: 662 keV, 24 centimetres of water, half layer 8.1 centimetres. D: 140.5 keV, 1.0 millimetre of lead, half layer 0.26 millimetres.")
def four(c):
    page(c, FULL, 2.3)
    h = 2.54 * 2.3
    rows = (("A", 511.0, "511 keV", "water", 10.0, "10 cm of water", "7.2 cm", 0.75), ("B", 661.7, "662 keV", "lead", 1.0, "1.0 cm of lead", "5.5 mm", 0.4), ("C", 661.7, "662 keV", "water", 24.0, "24 cm of water", "8.1 cm", 1.5), ("D", 140.5, "140.5 keV", "lead", 0.1, "1.0 mm of lead", "0.26 mm", 0.1))
    w = 3.2
    for k, (t, e, name, m, x, layer, hl, wide) in enumerate(rows):
        x0 = 0.05 + k * (w + 0.17)
        panel(c, x0, 0.1, x0 + w, h - 0.1, t)
        a = x0 + 1.75 - wide / 2
        slab(c, a, 2.0, a + wide, 4.3, WATER if m == "water" else LEAD, 0.75 if m == "water" else 0.5)
        wave(c, x0 + 0.15, 3.15, a - 0.03, 3.15, GAMMA, 0.08, 0.26, 1.4)
        words(c, x0 + w / 2, 4.75, name, colour=GAMMA)
        words(c, x0 + w / 2, 1.6, layer)
        words(c, x0 + w / 2, 0.82, ["half layer", hl], line=0.38)
        number, unit = hl.split()
        assert abs(float(number) / (1 if unit == "cm" else 10) / half(m, e) - 1) < 0.011


@figure("p10-05-problem-six-counts", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Six open rings with short bars over 0, 3, 6, 9, 12 and 15 centimetres of water. On an upright scale in steps of ten they fall from about 4,000 to about 950, nearly along a straight line.")
def six(c):
    page(c, FULL, 2.5)
    with open(os.path.join(DATA, "rys-counts", "extract", "water.csv"), encoding="utf-8") as f:
        rows = [tuple(int(v) for v in r) for r in list(csv.reader(r for r in f if not r.startswith("#")))[1:]]
    assert rows == [(0, 3988), (3, 3097), (6, 2250), (9, 1707), (12, 1311), (15, 955)]
    box = (1.7, 1.15, 12.6, 5.4)

    def at(x, n):
        return box[0] + (box[2] - box[0]) * x / 16, box[1] + (box[3] - box[1]) * math.log(n / 700) / math.log(5000 / 700)
    for n in range(700, 5001, 100):
        if (n < 1000 and n % 100 == 0) or (n >= 1000 and n % 500 == 0):
            named = n in (700, 1000, 2000, 3000, 4000, 5000)
            c.segment(at(0, n), at(16, n), color="light", width=0.8 if named else 0.35, layer=BACK)
            if named:
                words(c, box[0] - 0.12, at(0, n)[1], str(n), pos="left", gap=0)
    for x in range(17):
        c.segment(at(x, 700), at(x, 5000), color="light", width=0.8 if x % 3 == 0 else 0.35, layer=BACK)
        if x % 3 == 0:
            words(c, at(x, 700)[0], box[1] - 0.32, str(x))
    c.path([(box[0], box[1]), (box[2] + 0.3, box[1])], arrow="->", width=1.0)
    c.path([(box[0], box[1]), (box[0], box[3] + 0.3)], arrow="->", width=1.0)
    words(c, (box[0] + box[2]) / 2, 0.35, "water in cm", colour="mutedtext")
    words(c, box[0] - 0.25, box[3] + 0.58, "counts", pos="right", colour="mutedtext")
    for x, n in rows:
        u = math.sqrt(n)
        for v in (n - u, n + u):
            p = at(x, v)
            c.segment((p[0] - 0.1, p[1]), (p[0] + 0.1, p[1]), width=1.0)
        c.segment(at(x, n - u), at(x, n + u), width=1.0)
        ring(c, *at(x, n), r=0.075)
    says(c, 12.9, 5.95, "invented counts")


@figure("p10-05-problem-four-photons", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A crystal with four photons that come from the left. Photon 1 ends at once and gives 662. Photon 2 is thrown straight back out and gives 477. Photon 3 gives 100 and leaves downwards. Photon 4 gives 300 at one place and 200 at another and leaves on the right.")
def photons(c):
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 4.0, 10.4, 0.45, 6.2
    rect(c, x0, y0, x1, y1, colour=COUNT, width=1.2, fill=tint(COUNT, 0.9), layer=BACK)
    words(c, (x0 + x1) / 2, 6.55, "the crystal")
    assert round(edge(661.7)) == 477

    def fly(a, b, tip=True, per=0.26, size=0.07):
        wave(c, *a, *b, GAMMA, size, per, 1.4, tip=tip)

    def hit(p, t, dx=0.28, dy=0.3):
        dot(c, *p, BETA, 0.12)
        words(c, p[0] + dx, p[1] + dy, t, pos="right", gap=0, colour=BETA)
    for k, y in enumerate((5.5, 4.3, 2.65, 1.5)):
        words(c, 0.5, y, str(k + 1))
    fly((0.9, 5.5), (6.4, 5.5), tip=False)
    hit((6.4, 5.5), "662", 0.25, 0.0)
    fly((0.9, 4.3), (5.6, 4.3), tip=False)
    hit((5.6, 4.3), "477", 0.25, 0.0)
    fly((5.5, 4.15), (2.0, 3.45), per=0.62, size=0.1)
    fly((0.9, 2.65), (7.2, 2.65), tip=False)
    hit((7.2, 2.65), "100", 0.1, 0.35)
    fly((7.3, 2.62), (11.6, 2.3), per=0.31)
    fly((0.9, 1.5), (5.4, 1.5), tip=False)
    hit((5.4, 1.5), "300", 0.0, 0.35)
    fly((5.5, 1.47), (8.0, 1.0), tip=False, per=0.42)
    hit((8.0, 1.0), "200", 0.0, 0.35)
    fly((8.1, 1.02), (11.6, 1.3), per=0.62, size=0.1)


@figure("p10-05-problem-two-energies", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two straight lines over 0 to 60 centimetres of water, on an upright scale in steps of ten from 100 percent to 0.1 percent. The line for 662 keV falls to 0.6 percent at 60 centimetres. The line for 140.5 keV falls to 0.1 percent at 45 centimetres.")
def energies(c):
    page(c, FULL, 2.9)
    box = (1.7, 1.15, 12.6, 6.4)

    def at(x, v):
        return box[0] + (box[2] - box[0]) * x / 60, box[1] + (box[3] - box[1]) * (math.log10(v) + 1) / 3
    for v in (0.1, 1, 10, 100):
        for k in range(1, 10):
            if v * k <= 100:
                c.segment(at(0, v * k), at(60, v * k), color="light", width=0.8 if k == 1 else 0.35, layer=BACK)
        words(c, box[0] - 0.12, at(0, v)[1], f"{v:g}", pos="left", gap=0)
    for x in range(0, 61, 2):
        c.segment(at(x, 0.1), at(x, 100), color="light", width=0.8 if x % 10 == 0 else 0.35, layer=BACK)
        if x % 10 == 0:
            words(c, at(x, 0.1)[0], box[1] - 0.32, str(x))
    c.path([(box[0], box[1]), (box[2] + 0.3, box[1])], arrow="->", width=1.0)
    c.path([(box[0], box[1]), (box[0], box[3] + 0.3)], arrow="->", width=1.0)
    words(c, box[0] - 0.25, box[3] + 0.58, "percent that passes", pos="right", colour="mutedtext")
    words(c, (box[0] + box[2]) / 2, 0.35, "water in cm", colour="mutedtext")
    for e, t, colour, x in ((140.5, "140.5 keV", ALPHA, 30), (661.7, "662 keV", GAMMA, 40)):
        mu = math.log(2) / half("water", e)
        end = min(60, math.log(1000) / mu)
        line(c, at, ((0, 100), (end, 100 * share("water", e, end))), colour, 2.2)
        p = at(x, 100 * share("water", e, x))
        s = 1 if e > 200 else -1
        a = p[0] + (0.95 if s > 0 else -0.95)
        rect(c, a - 0.75, p[1] + 0.32 * s - 0.2, a + 0.75, p[1] + 0.32 * s + 0.2, colour=None, width=0, fill="#ffffff", layer=MAIN)
        words(c, a, p[1] + 0.32 * s, t, colour=colour)


@figure("p10-05-problem-own-photons", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A standing cylinder of water, 170 centimetres high, with a radius of 11.5 centimetres. Inside there are many starting points of photons. Some of the photons leave the cylinder, others end inside.")
def body(c):
    page(c, FULL, 2.6)
    xm, y0, hh, r = 6.7, 0.7, 5.2, 0.9
    k = hh / 170
    r = 11.5 * k * 2.2                                              # drawn wider than it is
    for y in (y0, y0 + hh):
        c.path([(xm + r * math.cos(t / 30 * math.pi), y + 0.2 * math.sin(t / 30 * math.pi)) for t in range(60)], closed=True, color=WATER, width=1.0, fill=tint(WATER, 0.8), layer=BACK)
    rect(c, xm - r, y0, xm + r, y0 + hh, colour=None, width=0, fill=tint(WATER, 0.85), layer=BACK)
    for s in (-1, 1):
        c.segment((xm + s * r, y0), (xm + s * r, y0 + hh), color=WATER, width=1.0)
    rng = random.Random(12)
    for i in range(15):
        x, y = xm + rng.uniform(-0.5, 0.75 if i % 2 == 0 else 0.15) * r * (-1) ** (i // 2), y0 + 0.3 + (hh - 1.0) * i / 14
        a = rng.uniform(-0.12, 0.12) + (math.pi if i // 2 % 2 else 0)
        out = i % 2 == 0
        long_ = 2.6 if out else 0.45
        dot(c, x, y, GAMMA, 0.055)
        q = (x + long_ * math.cos(a), y + long_ * math.sin(a))
        wave(c, x, y, *q, GAMMA, 0.05, 0.24, 1.1, tip=out)
        if not out:
            dot(c, *q, BETA, 0.075)
    c.path([(xm + 3.2, y0), (xm + 3.2, y0 + hh)], arrow="<->", width=0.8)
    words(c, xm + 3.35, y0 + hh / 2, "170 cm", pos="right", gap=0)
    c.segment((xm, y0 + hh), (xm + r, y0 + hh), width=1.1)
    words(c, xm + r + 0.15, y0 + hh + 0.2, "11.5 cm", pos="right", gap=0)
    words(c, 0.3, 3.6, ["water, 70 kg", "photons of", "1461 keV"], pos="right", gap=0)
    words(c, W - 0.05, 0.3, "drawn 2.2 times as thick as it is", pos="left", gap=0, colour="mutedtext")
    assert abs(math.pi * 11.5**2 * 170 / 1000 - 70) < 1
