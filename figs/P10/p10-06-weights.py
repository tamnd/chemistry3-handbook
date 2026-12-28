"""P10, Chapter 6, Section 6.2. The weights for rays and for organs, two nuclei with the same number of breaks, and a check with six pairs."""

# names
from _p10_06 import ALPHA, BETA, FILL, FULL, GAMMA, GREY, LINE, MAIN, MARK, METAL, cross, figure, grid, math, page, panel, random, rect, says, tint, words
# end

RAYS = (("gamma and X-rays", 1, GAMMA), ("electrons", 1, BETA), ("protons", 2, METAL), ("alpha particles", 20, ALPHA))          # the set of 2007
ORGANS = ((0.12, ("lungs", "stomach", "colon", "red marrow", "breast", "all others")), (0.08, ("glands for egg cells and sperm",)),
          (0.04, ("bladder", "gullet", "liver", "thyroid")), (0.01, ("bone surface", "brain", "salivary glands", "skin")))           # the set of 2007
assert abs(sum(w * len(names) for w, names in ORGANS) - 1) < 1e-12


@figure("p10-06-weights-for-rays", size=(FULL, 2.0), kind="graph",
        alt="Four bars for the weight of a kind of ray. Gamma and X-rays 1, electrons 1, protons 2, alpha particles 20.")
def rays(c):
    page(c, FULL, 2.0)
    x0, s = 3.6, 0.44
    for k, (t, v, colour) in enumerate(RAYS):
        y = 4.45 - 0.88 * k
        rect(c, x0, y - 0.28, x0 + s * v, y + 0.28, colour=colour, width=1.0, fill=tint(colour, 0.5), layer=FILL)
        words(c, x0 - 0.2, y, t, pos="left")
        words(c, x0 + s * v + 0.15, y, r"\textbf{" + str(v) + "}", pos="right")
    c.path([(x0, 1.25), (x0 + 20 * s + 0.6, 1.25)], arrow="->", width=1.0)
    c.segment((x0, 1.25), (x0, 4.95), width=1.0)
    for v in (0, 5, 10, 15, 20):
        c.segment((x0 + s * v, 1.17), (x0 + s * v, 1.25), width=0.8)
        words(c, x0 + s * v, 0.92, str(v))
    words(c, 3.4, 0.4, "Neutrons: the weight depends on their energy.", pos="right", colour="mutedtext")
    words(c, 13.2, 0.4, "weight", pos="left", colour="mutedtext")


@figure("p10-06-weights-for-organs", size=(FULL, 2.6), kind="graph",
        alt="A bar of one hundred percent in fifteen pieces. Six pieces of 12 percent: lungs, stomach, colon, red marrow, breast, and all others together. One piece of 8 percent: the glands for egg cells and sperm. Four pieces of 4 percent: bladder, gullet, liver, thyroid. Four pieces of 1 percent: bone surface, brain, salivary glands, skin.")
def organs(c):
    page(c, FULL, 2.6)
    x0, x1 = 0.4, 13.3
    x, colours = x0, ("#0F6868", "#B45309", "#1D4ED8", "#7C3AED")
    for (w, names), colour in zip(ORGANS, colours):
        a = x
        for t in names:
            b = x + w * (x1 - x0)
            rect(c, x, 3.9, b, 5.3, colour=colour, width=1.0, fill=tint(colour, 0.6), layer=FILL)
            if w == 0.12:
                words(c, (x + b) / 2, 4.6, t.split() if " " in t else t)
            x = b
        m = (a + x) / 2
        share = round(100 * w * len(names))
        c.path([(a + 0.05, 5.5), (a + 0.05, 5.62), (x - 0.05, 5.62), (x - 0.05, 5.5)], color=colour, width=1.0)
        words(c, m, 5.95, f"{share}" + r"\,\%", colour=colour)
    assert abs(x - x1) < 1e-9
    rows = (("each 12", "lungs, stomach, colon, red marrow, breast, all others together"), ("8", "glands for egg cells and sperm"), ("each 4", "bladder, gullet, liver, thyroid"), ("each 1", "bone surface, brain, salivary glands, skin"))
    for k, ((n, t), colour) in enumerate(zip(rows, colours)):
        y = 3.2 - 0.62 * k
        rect(c, 0.5, y - 0.16, 0.82, y + 0.16, colour=colour, width=0.9, fill=tint(colour, 0.6), layer=FILL)
        words(c, 1.05, y, n + r"\,\%", pos="right")
        words(c, 2.7, y, t, pos="right")
    words(c, 0.4, 0.55, "All pieces together: 100\\,\\%, the whole body.", pos="right", colour="mutedtext")


@figure("p10-06-same-gray-other-sievert", size=(FULL, 2.9), kind="particles",
        alt="Two circles, the nuclei of two cells. In the left one three thin tracks cross and twelve small red crosses lie far apart along them. In the right one a single straight track carries twelve crosses close together.")
def nuclei(c):
    page(c, FULL, 2.9)
    rng = random.Random(3)
    for k, (x, t) in enumerate(((3.45, "three electrons"), (10.25, "one alpha particle"))):
        panel(c, x - 3.15, 1.35, x + 3.15, 7.05, r"\textbf{" + t + "}")
        c.circle((x, 3.95), 2.25, color=GREY, width=1.2, fill=tint("#7C3AED", 0.9), layer=FILL)
        for i in range(9):                                       # pieces of the long molecule
            a, r = 2 * math.pi * i / 9 + 0.3, 1.45 if i % 2 else 0.7
            p, q = x + r * math.cos(a), 3.95 + r * math.sin(a)
            c.path([(p + 0.32 * math.cos(b), q + 0.2 * math.sin(2 * b)) for b in [2 * math.pi * j / 40 for j in range(41)]], color="#8B93A1", width=1.1, layer=MAIN)
        n = 0
        if k == 0:
            for (x0, y0), (x1, y1), bend, places in (((-2.7, 1.2), (2.7, 1.5), -0.5, (5, 10, 15, 26)), ((-2.6, -1.5), (2.5, 0.1), 0.6, (6, 12, 21, 26)),
                                                     ((-1.2, -2.5), (1.9, 2.4), 0.5, (6, 10, 18, 24))):
                pts = [(x + x0 + (x1 - x0) * s / 30, 3.95 + y0 + (y1 - y0) * s / 30 + bend * math.sin(math.pi * s / 30)) for s in range(31)]
                c.path(pts, color=BETA, width=1.2, dash="dashed", layer=MARK)
                for s in places:
                    cross(c, *pts[s], 0.11)
                    n += 1
        else:
            c.segment((x - 2.7, 2.9), (x + 2.7, 4.9), color=ALPHA, width=2.4, layer=MARK)
            for i in range(12):
                s = -0.72 + 0.115 * i
                cross(c, x + 2.7 * s, 3.9 + 1.0 * s + rng.choice((-0.09, 0.09)), 0.11)
                n += 1
        assert n == 12
        words(c, x, 0.9, ("12 breaks, far apart", "12 breaks, close together")[k], colour="mutedtext")
    says(c, 13.35, 0.35, "drawn from an invented pattern")


@figure("p10-06-check-gray-to-sievert", size=(FULL, 2.6), kind="drawing",
        alt="A table with six pairs A to F and an empty column for yes or no. A: 3 milligray of X-rays to the whole body, and 2 milligray of gamma rays to the whole body. B: 4 and 6 millisievert, both effective doses. C: 5 milligray to the lungs, and 5 millisievert effective dose. D: 1000 becquerel in a jar, and 1 milligray. E: 2 milligray from alpha particles to the lungs, and 10 milligray from electrons to the lungs. F: 3 millisievert in a year, and 0.01 millisievert in an hour.")
def pairs(c):
    page(c, FULL, 2.6)
    rows = [("", "First number", "Second number", "Yes or no?"),
            ("A", "3 mGy, X-rays, whole body", "2 mGy, gamma rays, whole body", None), ("B", "4 mSv, effective dose", "6 mSv, effective dose", None),
            ("C", "5 mGy to the lungs", "5 mSv, effective dose", None), ("D", "1000 Bq in a jar", "1 mGy", None),
            ("E", "2 mGy, alpha, lungs", "10 mGy, electrons, lungs", None), ("F", "3 mSv in a year", "0.01 mSv in an hour", None)]
    grid(c, 0.4, 6.3, (0.7, 4.8, 5.3, 2.1), rows, height=0.82, left=(1, 2))
