"""P10, Chapter 5, Section 5.2 and the second lab: an alpha particle in a crowd, its loss, two photographs of tracks, skin, lung and paper, and a check."""

import os

from chb.figlib import photo

# names
from _p10_rys import ALPHA, BACK, BETA, FULL, GREY, LABEL, LINE, MAIN, MARK, PAIR, PAPER, SKIN, WATER, W, alpha, arrow, dot, figure, math, page, panel, person, plot, random, rect, slab, small, soft, stone, tint, words
# end

PHOTOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "photos")

# The way in cm, the energy that is left in MeV and the pairs on one millimetre, for 5.49 MeV in air of 1.205 mg/cm³. Added up in small steps
# from the stopping power that ASTAR gave for single energies on 28 December 2026 (niststar2026), at 34 eV for a pair.
LOSS = ((0, 5.49, 2527), (0.30, 5.23, 2615), (0.60, 4.96, 2714), (0.90, 4.67, 2826), (1.20, 4.38, 2954), (1.50, 4.07, 3104), (1.80, 3.75, 3282), (2.10, 3.40, 3500), (2.40, 3.03, 3774), (2.70, 2.63, 4138),
        (3.00, 2.18, 4650), (3.20, 1.85, 5128), (3.40, 1.48, 5798), (3.50, 1.28, 6228), (3.60, 1.06, 6681), (3.70, 0.82, 7077), (3.75, 0.70, 7160), (3.80, 0.58, 7105), (3.85, 0.46, 6850), (3.90, 0.35, 6344),
        (3.95, 0.25, 5576), (4.00, 0.16, 4584), (4.05, 0.09, 3467), (4.10, 0.04, 2318), (4.13, 0.0, 0))
# the pairs under the curve are the pairs of the whole energy
assert abs(sum((b[0] - a[0]) * 10 * (a[2] + b[2]) / 2 for a, b in zip(LOSS, LOSS[1:])) / (5.49e6 / PAIR) - 1) < 0.01


@figure("p10-05-alpha-against-the-crowd", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="A heavy ball with the letter alpha flies in a straight line to the right through many small rings with a minus sign. Behind it eight of the rings have been thrown aside, up and down, each with an arrow. In front of it they are still in their places.")
def crowd(c):
    page(c, FULL, 2.0)
    y = 2.6
    rng = random.Random(7)
    c.segment((0.2, y), (8.1, y), color=ALPHA, width=2.8, layer=BACK)
    alpha(c, 8.4, y, 0.36)
    arrow(c, 8.85, y, 9.8, y, ALPHA, 2.2)
    for k in range(8):
        x = 0.9 + 0.95 * k + rng.uniform(-0.1, 0.1)
        s = 1 if k % 2 else -1
        dx, dy = rng.uniform(0.3, 0.6), rng.uniform(0.7, 1.05)
        c.path([(x, y + 0.12 * s), (x + dx * 0.88, y + s * dy * 0.88)], color=BETA, width=1.1, arrow="->", dash="dashed")
        small(c, x + dx * 1.08, y + s * dy * 1.12)
    for i in range(14):
        for j in range(5):
            x, v = 0.6 + 0.95 * i + rng.uniform(-0.2, 0.2), 0.5 + 1.05 * j + rng.uniform(-0.18, 0.18)
            if abs(v - y) > 1.45 or (x > 10.1 and abs(v - y) < 1.45):
                if 0.2 < v < 4.9 and x < W - 0.2:
                    small(c, x, v, colour=GREY)


@figure("p10-05-loss-along-the-way", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A curve over the way in air from 0 to 4.1 centimetres. It begins at 2,500 pairs of ions for each millimetre, rises slowly to 4,700 at 3 centimetres, then steeply to 7,200 at 3.75, and falls to nothing at 4.1.")
def loss(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.6, 1.2, 12.7, 5.9), (0, 4.5), (0, 8000), (0, 1, 2, 3, 4), (0, 2000, 4000, 6000, 8000), "way in air in cm", "pairs of ions on each millimetre", grid=True, ytick=lambda v: f"{v:,}")
    pts = [at(x, n) for x, _, n in LOSS]
    c.path([at(0, 0), *pts], closed=True, color=None, width=0, fill=tint(ALPHA, 0.8), layer=BACK)
    c.path(pts, color=ALPHA, width=2.2)
    for x, n, t, dx, dy, pos in ((0, 2527, "it starts with 5.49 MeV", 0.35, 0.65, "right"), (3.0, 4650, "2.2 MeV left", -0.3, 0.45, "left"), (3.75, 7160, "0.7 MeV left", -0.45, 0.1, "left")):
        p = at(x, n)
        dot(c, *p, ALPHA)
        words(c, p[0] + dx, p[1] + dy, t, pos=pos, gap=0)
    words(c, *at(1.7, 1300), ["the whole area:", "161,000 pairs"])
    words(c, *at(4.17, 700), "the end", pos="right", gap=0)
    assert round(5.49e6 / PAIR, -3) == 161000


def letter(c, p, t, r=0.21):
    c.circle(p, r, fill="#ffffff", color="#ffffff", width=0.5, layer=MARK)
    c.text(p, t, color="#111111", gap=0)


@figure("p10-05-tracks-in-a-cloud-chamber", size=(FULL, 1.42), aspect="auto", kind="photograph",
        alt="A dark photograph with bright tracks. At the lower left a short, straight and thick track with the letter a. From the left to the upper right a long straight track with the letter b. Small hooks stand at its sides, and the largest has the letter c.")
def tracks(c):
    page(c, FULL, 1.42)
    p = photo.show(c, photo.read(os.path.join(PHOTOS, "cloud-chamber-two-tracks")), W - 0.1, (0.05, 2.54 * 1.42 - 0.02), bar=False, credit=False)
    letter(c, p.p((95, 265)), r"$a$")
    letter(c, p.p((770, 35)), r"$b$")
    letter(c, p.p((575, 45)), r"$c$")


@figure("p10-05-lab-read-the-tracks", size=(FULL, 2.99), aspect="auto", kind="photograph",
        alt="The floor of a cloud chamber, seen at a slant, with six tracks named by letters. A is short, thick and straight. B is long, thick and straight, with small hooks. C is thin and bent many times. D is a long straight chain of drops. E is thin and a little bent. F is a short chain of drops near the lower edge.")
def lab_tracks(c):
    page(c, FULL, 2.99)
    p = photo.show(c, photo.read(os.path.join(PHOTOS, "cloud-chamber-tracks")), W - 0.1, (0.05, 2.54 * 2.99 - 0.02), bar=False, credit=False)
    for t, q in (("A", (165, 640)), ("B", (240, 497)), ("C", (735, 170)), ("D", (1090, 185)), ("E", (392, 138)), ("F", (570, 600))):
        letter(c, p.p(q), t)


@figure("p10-05-skin-lung-paper", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three columns on one scale of depth from 0 to 100 micrometres. In the skin a dead layer ends somewhere between 10 and 40 micrometres, and the arrow of the alpha particle ends at 43. In the lung there are living cells from the surface on, and the arrow ends at 43 too. In a sheet of paper 100 micrometres thick it ends at 63.")
def skin(c):
    page(c, FULL, 2.9)
    top, low = 6.0, 1.0

    def y(d):
        return top - (top - low) * d / 100
    for d in (0, 20, 40, 60, 80, 100):
        c.segment((1.25, y(d)), (1.35, y(d)), width=0.8)
        words(c, 1.2, y(d), str(d), pos="left", gap=0)
    c.segment((1.35, y(0)), (1.35, y(100)), width=0.9)
    words(c, 0.1, top + 0.75, "depth in µm", pos="right", gap=0, colour="mutedtext")
    rng = random.Random(5)
    x0s, w = (2.1, 6.05, 10.0), 3.2
    for x0, t in zip(x0s, ("skin, from outside", "lung, from inside", "a sheet of paper")):
        words(c, x0 + w / 2, top + 0.75, t)
    # living cells of about 10 to 15 micrometres
    for x0, start in ((x0s[0], 24), (x0s[1], 0)):
        rect(c, x0, y(100), x0 + w, y(start), colour=SKIN, width=0.8, fill=tint(SKIN, 0.75), layer=BACK)
        d = start + 7
        row = 0
        while d < 97:
            for i in range(5):
                x = x0 + 0.35 + 0.63 * i + (0.0 if row % 2 else 0.12) + rng.uniform(-0.04, 0.04)
                if x < x0 + w - 0.25:
                    c.circle((x, y(d)), 0.075, fill=tint(SKIN, 0.2), color=SKIN, width=0.5)
            for i in range(1, 5):
                xx = x0 + 0.63 * i + (0.0 if row % 2 else 0.12)
                c.segment((xx, y(min(d + 7, 100))), (xx, y(d - 7)), color=SKIN, width=0.5, layer=BACK)
            if d + 7 < 100:
                c.segment((x0, y(d + 7)), (x0 + w, y(d + 7)), color=SKIN, width=0.5, layer=BACK)
            d += 14
            row += 1
    x0 = x0s[0]
    rect(c, x0, y(24), x0 + w, y(0), colour=LINE, width=0.8, fill=tint(PAPER, 0.7), layer=BACK)
    for d in (4, 8, 12, 16, 20):
        c.segment((x0, y(d)), (x0 + w, y(d)), color=PAPER, width=0.6)
    for d in (10, 40):
        c.segment((x0 - 0.12, y(d)), (x0 + w + 0.12, y(d)), color=LINE, width=1.0, dash="dashed")
    # paper: threads
    x0 = x0s[2]
    rect(c, x0, y(100), x0 + w, y(0), colour=PAPER, width=0.9, fill=tint(PAPER, 0.85), layer=BACK)
    for _ in range(46):
        u, v = x0 + rng.uniform(0.5, w - 0.5), rng.uniform(5, 95)
        t = rng.uniform(-0.35, 0.35)
        c.path([(u - 0.42, y(v) - 0.42 * t), (u, y(v) + 0.05), (u + 0.42, y(v) + 0.42 * t)], color=tint(PAPER, 0.35), width=1.0, layer=BACK)
    for x0, d, t in ((x0s[0], 43, "43"), (x0s[1], 43, "43"), (x0s[2], 63, "63")):
        x = x0 + 1.95
        c.segment((x, y(0) + 0.3), (x, y(d)), color=ALPHA, width=2.8, layer=MAIN)
        dot(c, x, y(d), ALPHA, 0.11)
        rect(c, x + 0.2, y(d) - 0.18, x + 0.75, y(d) + 0.18, colour=None, width=0, fill="#ffffff", layer=MAIN)
        words(c, x + 0.48, y(d), t)
        alpha(c, x, y(0) + 0.24, 0.17)
    words(c, x0s[0] + w / 2, 0.55, ["the dead layer ends", "between the broken lines"], line=0.36)
    words(c, x0s[1] + w / 2, 0.55, ["living cells", "from the surface on"], line=0.36)
    words(c, x0s[2] + w / 2, 0.55, ["80 g for each", "square metre"], line=0.36)
    # the range in paper with 80 g/m² = 8 mg/cm² on 100 micrometres, and the 5 mg/cm² of the text
    assert abs(5.0 / 8.0 * 100 - 63) < 1


@figure("p10-05-check-outside-or-inside", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Three panels with the same source. First, the source and a sheet of paper, with the question whether one comes through. Second, the source and ten centimetres of air before a hand, with the question whether one arrives. Third, a person who breathes, with the source as dust in the air, and the question which layer stops them.")
def check(c):
    page(c, FULL, 1.95)
    h = 2.54 * 1.95
    w = 4.35
    titles = ("behind a sheet of paper", "ten centimetres away", "in the air that is breathed")
    asks = ("Does one come through?", "Does one arrive?", "Which layer stops them?")
    xs = [0.05 + k * (w + 0.15) for k in range(3)]
    for x0, t, q in zip(xs, titles, asks):
        panel(c, x0, 0.1, x0 + w, h - 0.1, t)
        words(c, x0 + w / 2, 0.45, q, colour=ALPHA)
    x0 = xs[0]
    stone(c, x0 + 1.0, 1.85, 0.75)
    slab(c, x0 + 2.75, 1.1, x0 + 2.85, 3.9, PAPER, 0.6)
    for d in (0.35, 0.0, -0.35):
        c.path([(x0 + 1.6, 2.2 + 0.5 * d), (x0 + 2.35, 2.2 + 1.4 * d)], color=ALPHA, width=1.4, arrow="->")
    words(c, x0 + 3.5, 2.4, "?")
    x0 = xs[1]
    stone(c, x0 + 0.65, 1.85, 0.75)
    for d in (0.35, 0.0, -0.35):
        c.path([(x0 + 1.2, 2.2 + 0.5 * d), (x0 + 1.9, 2.2 + 1.4 * d)], color=ALPHA, width=1.4, arrow="->")
    c.path([(x0 + 0.65, 1.45), (x0 + 3.3, 1.45)], arrow="<->", width=0.8)
    words(c, x0 + 2.0, 1.12, "10 cm")
    # a hand from the side, upright: the palm to the left
    hx, hy = x0 + 3.3, 1.75
    out = [(-0.05, 0.0), (0.0, 0.5), (-0.12, 0.72), (-0.42, 0.98), (-0.44, 1.14), (-0.3, 1.16), (0.02, 0.98), (0.04, 1.75), (0.12, 1.95), (0.24, 1.95), (0.31, 1.75), (0.38, 0.8), (0.36, 0.45), (0.42, 0.0)]
    c.path([(hx + a, hy + b) for a, b in soft(out, closed=True)], closed=True, color=SKIN, width=1.1, fill=tint(SKIN, 0.55))
    x0 = xs[2]
    person(c, x0 + 2.2, 0.85, 2.9, SKIN, 0.6)
    rng = random.Random(3)
    for i in range(8):
        for j in range(5):
            u, v = 0.45 + 0.5 * i + rng.uniform(-0.17, 0.17), 1.05 + 0.62 * j + rng.uniform(-0.2, 0.2)
            if abs(u - 2.2) > 0.65 and not (u < 2 and abs(v - 3.45) < 0.12):
                dot(c, x0 + u, v, ALPHA, 0.04)
    c.path([(x0 + 1.05, 3.45), (x0 + 1.8, 3.45)], color=WATER, width=1.4, arrow="->")
