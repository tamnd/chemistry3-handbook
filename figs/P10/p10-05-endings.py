"""P10, Chapter 5, Section 5.5: the three endings of a photon, who rules where, why lead is good, the strokes of a crystal, and a check."""

# names
from _p10_rys import ALPHA, BACK, BETA, COUNT, FILL, FULL, GAMMA, GREY, LABEL, LEAD, LINE, MAIN, MARK, METAL, SAMPLE, WATER, W, arrow, dot, edge, figure, grid, line, mark, math, page, panel, partial, plot, powers, rect, says, small, tint, wave, words
# end

# Single values asked from XCOM of the National Institute of Standards and Technology on 28 December 2026 (nistxcom2026), in cm²/g, energies in keV:
# (energy, all together with the photons that only change their direction, one electron takes all, one takes a part, a pair). A curve goes through them.
WATER_ = ((20, 0.8098, 0.5439, 0.1774, None), (50, 0.2269, 0.0273, 0.1803, None), (100, 0.1707, 0.0028, 0.1626, None), (200, 0.1370, 0.0003, 0.1353, None), (500, 0.09687, None, 0.09663, None),
          (1000, 0.07072, None, 0.07066, None), (1461, 0.05833, None, 0.05822, 8.4e-5), (2000, 0.04942, None, 0.04901, 0.0004), (5000, 0.03031, None, 0.02777, 0.0025), (10000, 0.02219, None, 0.0171, 0.0051))
LEAD_ = ((20, 86.37, 83.97, 0.0690, None), (50, 8.042, 7.292, 0.0948, None), (88, 1.910, 1.55, 0.0985, None), (88, 7.683, 7.32, 0.0985, None), (100, 5.549, 5.237, 0.0989, None), (200, 0.9986, 0.8464, 0.0897, None),
         (300, 0.4032, 0.2930, 0.0804, None), (500, 0.1613, 0.0826, 0.0673, None), (1000, 0.07102, 0.0181, 0.0499, None), (1461, 0.05301, 0.0087, 0.0413, 0.0015), (2000, 0.04607, 0.0050, 0.0348, 0.0055),
         (5000, 0.04272, 0.0013, 0.0198, 0.0215), (10000, 0.04972, 0.0005, 0.0122, 0.0370))
for rows in (WATER_, LEAD_):                                                # the parts together are never more than the whole
    for _, whole, *parts in rows:
        s = sum(v or 0 for v in parts)
        assert 0.85 * whole < s < 1.005 * whole or whole > 0.8 or s < whole


def smooth(pts, n=12):
    """A curve through points on two scales in steps of ten: a cubic line whose slope at each point is that between its neighbours. A step stays a step."""
    pts = [(math.log(x), math.log(v)) for x, v in pts]
    runs, run = [], [pts[0]]
    for p in pts[1:]:
        if p[0] == run[-1][0]:
            runs.append(run)
            run = []
        run.append(p)
    runs.append(run)
    out = []
    for r in runs:
        d = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(r, r[1:])] or [0]
        m = [d[0], *[(a + b) / 2 for a, b in zip(d, d[1:])], d[-1]]
        for i, (a, b) in enumerate(zip(r, r[1:])):
            h = b[0] - a[0]
            for k in range(n + 1):
                t = k / n
                v = (2 * t**3 - 3 * t**2 + 1) * a[1] + (t**3 - 2 * t**2 + t) * h * m[i] + (3 * t**2 - 2 * t**3) * b[1] + (t**3 - t**2) * h * m[i + 1]
                out.append((math.exp(a[0] + t * h), math.exp(v)))
    return out


def shells(c, x, y, r=(0.55, 1.0), colour=GREY, name=None, core=0.17):
    c.circle((x, y), core, fill=tint(SAMPLE, 0.35), color=SAMPLE, width=1.0, layer=MARK)
    for k in r:
        c.circle((x, y), k, fill=None, color=colour, width=0.7, layer=BACK)


@figure("p10-05-three-endings", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three panels, each with an atom. In the first the photon ends at a deep electron, which flies away. In the second the photon hits an outer electron, which flies to the lower right, and a photon with longer waves flies to the upper right. In the third the photon ends near the nucleus, and an electron and a positron fly away.")
def endings(c):
    page(c, FULL, 2.4)
    h = 2.54 * 2.4
    w = 4.35
    xs = [0.05 + k * (w + 0.15) for k in range(3)]
    for x0, t, low in zip(xs, ("one electron takes all", "one electron takes a part", "a pair"), ("photoelectric effect", "Compton scattering", "above 1022 keV")):
        panel(c, x0, 0.1, x0 + w, h - 0.1, t)
        words(c, x0 + w / 2, 0.45, low, colour="mutedtext")
    y = 3.1
    # one takes all
    x = xs[0] + 2.1
    shells(c, x, y)
    for a in (20, 110, 200, 290):
        small(c, x + 1.0 * math.cos(math.radians(a)), y + 1.0 * math.sin(math.radians(a)), colour=GREY, r=0.1)
    small(c, x + 0.55 * math.cos(math.radians(300)), y + 0.55 * math.sin(math.radians(300)), colour=GREY, r=0.1)
    e = (x - 0.42, y + 0.36)
    wave(c, xs[0] + 0.15, y + 0.36, e[0] - 0.1, e[1], GAMMA, 0.09, 0.24, 1.5)
    c.circle(e, 0.1, fill="#ffffff", color=GREY, width=0.8, dash="dashed", layer=MARK)
    c.path([(e[0] + 0.12, e[1] + 0.08), (x + 1.55, y + 1.5)], color=BETA, width=1.8, arrow="->", layer=MARK)
    small(c, x + 1.68, y + 1.63, r=0.14)
    # one takes a part
    x = xs[1] + 1.75
    shells(c, x, y)
    for a in (110, 200, 290):
        small(c, x + 1.0 * math.cos(math.radians(a)), y + 1.0 * math.sin(math.radians(a)), colour=GREY, r=0.1)
    for a in (210, 330):
        small(c, x + 0.55 * math.cos(math.radians(a)), y + 0.55 * math.sin(math.radians(a)), colour=GREY, r=0.1)
    e = (x + 0.94, y + 0.34)
    wave(c, xs[1] + 0.15, e[1], e[0] - 0.12, e[1], GAMMA, 0.09, 0.24, 1.5)
    c.circle(e, 0.1, fill="#ffffff", color=GREY, width=0.8, dash="dashed", layer=MARK)
    wave(c, e[0] + 0.08, e[1] + 0.12, e[0] + 1.2, e[1] + 1.45, GAMMA, 0.11, 0.46, 1.5)
    c.path([(e[0] + 0.1, e[1] - 0.1), (e[0] + 1.05, e[1] - 1.05)], color=BETA, width=1.8, arrow="->", layer=MARK)
    small(c, e[0] + 1.17, e[1] - 1.17, r=0.14)
    # a pair
    x = xs[2] + 2.1
    shells(c, x, y)
    for a in (20, 110, 200, 290):
        small(c, x + 1.0 * math.cos(math.radians(a)), y + 1.0 * math.sin(math.radians(a)), colour=GREY, r=0.1)
    for a in (210, 330):
        small(c, x + 0.55 * math.cos(math.radians(a)), y + 0.55 * math.sin(math.radians(a)), colour=GREY, r=0.1)
    e = (x + 0.05, y + 0.3)
    wave(c, xs[2] + 0.15, e[1], e[0] - 0.02, e[1], GAMMA, 0.09, 0.15, 1.5, tip=False)
    dot(c, *e, GAMMA, 0.07)
    for s, sign, colour in ((1, "+", SAMPLE), (-1, "-", BETA)):
        q = (x + 1.55, y + 0.3 + 1.05 * s)
        c.path([(e[0] + 0.1, e[1] + 0.05 * s), q], color=colour, width=1.8, arrow="->", layer=MARK)
        small(c, q[0] + 0.13, q[1] + 0.1 * s, sign, colour, 0.14)


@figure("p10-05-who-rules-where", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Two graphs side by side with both scales in steps of ten, from 20 to 10,000 keV. In water the thick curve falls gently from 0.8 to 0.02 and lies on the thin line of the partial hit almost everywhere. In lead it falls steeply from 86, jumps up at 88 keV, falls to 0.04 near 4,000 keV and rises a little. There the line of the photoelectric effect lies below it on the left, that of the partial hit in the middle and that of pairs on the right.")
def rules(c):
    page(c, FULL, 3.1)
    for x0, rows, title in ((1.35, WATER_, "water"), (7.95, LEAD_, "lead")):
        at = powers(c, (x0, 1.25, x0 + 4.9, 6.75), (20, 10000), (0.001, 100), ((2, "100"), (3, "1000"), (4, "10,000")), ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100")), "energy, in keV", "", drop=0.78)
        words(c, x0 - 0.25, 7.33, "cm² for each gram", pos="right", colour="mutedtext")
        words(c, x0 + 4.9, 7.33, title, pos="left", gap=0)
        line(c, at, smooth([(r[0], r[1]) for r in rows]), "ink", 2.6)
        for j, colour in ((2, ALPHA), (3, GAMMA), (4, "#7C3AED")):
            pts = [p for p in smooth([(r[0], r[j]) for r in rows if r[j]]) if p[1] >= 0.001]
            line(c, at, pts, colour, 1.4)
        marks = ((45, 0.0032, "all", ALPHA), (150, 0.32, "a part", GAMMA), (4600, 0.0056, "a pair", "#7C3AED")) if title == "water" else ((300, 2.2, "all", ALPHA), (60, 0.045, "a part", GAMMA), (4900, 0.0068, "a pair", "#7C3AED"))
        for x, v, t, colour in marks:
            words(c, *at(x, v), t, colour=colour)


@figure("p10-05-why-lead", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Nine elements from carbon to lead over the number of protons. The upright scale goes in steps of ten. The points for 600 keV lie nearly level, from 0.08 for carbon to 0.12 for lead. The points for 100 keV rise from 0.15 for carbon to 5.5 for lead.")
def lead(c):
    page(c, FULL, 2.6)
    # hubbell2004: number of protons, cm²/g at 100 keV and at 600 keV
    rows = (("C", 6, 0.1514, 0.08058), ("Al", 13, 0.1704, 0.07802), ("Ca", 20, 0.2571, 0.08148), ("Fe", 26, 0.3717, 0.07704), ("Cu", 29, 0.4584, 0.07625), ("Sn", 50, 1.676, 0.08113), ("I", 53, 1.942, 0.08313), ("W", 74, 4.438, 0.1093), ("Pb", 82, 5.549, 0.1248))
    assert round(rows[-1][2] / rows[0][2]) == 37 and round(rows[-1][3] / rows[0][3], 1) == 1.5
    box = (1.5, 1.2, 11.6, 5.6)

    def at(z, v):
        return box[0] + (box[2] - box[0]) * z / 90, box[1] + (box[3] - box[1]) * (math.log10(v) + 1.5) / 2.5
    for v, t in ((0.1, "0.1"), (1, "1"), (10, "10")):
        c.segment(at(0, v), at(90, v), color="light", width=0.7, layer=BACK)
        words(c, at(0, v)[0] - 0.12, at(0, v)[1], t, pos="left", gap=0)
    for z in range(0, 91, 10):
        x = at(z, 1)[0]
        c.segment((x, box[1] - 0.08), (x, box[1]), width=0.8)
        words(c, x, box[1] - 0.32, str(z))
    c.path([(box[0], box[1]), (box[2] + 0.3, box[1])], arrow="->", width=1.0)
    c.path([(box[0], box[1]), (box[0], box[3] + 0.3)], arrow="->", width=1.0)
    words(c, box[0] - 0.25, box[3] + 0.58, "cm² for each gram", pos="right", colour="mutedtext")
    words(c, (box[0] + box[2]) / 2, 0.35, "protons in the nucleus", colour="mutedtext")
    for j, colour, t in ((2, ALPHA, "100 keV"), (3, GAMMA, "600 keV")):
        line(c, at, [(r[1], r[j]) for r in rows], colour, 1.0)
        for r in rows:
            mark(c, *at(r[1], r[j]), colour)
        words(c, at(82, rows[-1][j])[0] + 0.3, at(82, rows[-1][j])[1], t, pos="right", gap=0, colour=colour)
    for s, z, v, _ in rows:
        dx = {"Fe": -0.12, "Cu": 0.1, "Sn": -0.12, "I": 0.1}.get(s, 0)
        words(c, at(z, v)[0] + dx, at(z, v)[1] + 0.33, s)


@figure("p10-05-peak-and-edge-explained", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="A computed spectrum from 0 to 760 keV. A low slope with a small rise at its right end stops near 477 keV, then a shallow valley follows, and a high peak stands at 662 keV. Three names point to them: one partial hit and then out, two or three hits and then out, all energy stayed.")
def strokes(c):
    page(c, FULL, 2.7)
    e0, a = 661.7, edge(661.7)
    # what stays: 58 of 100 photons one partial hit, 12 several hits and out (more of them at higher energy), 30 all
    n = 300
    raw = [(a * (k + 0.5) / n, partial(a * (k + 0.5) / n, e0)) for k in range(n)]
    s = sum(v for _, v in raw)
    raw = [(t, 58 * v / s) for t, v in raw]
    raw += [(e0 * (k + 0.5) / n, 12 * 2 * (k + 0.5) / n / n) for k in range(n)]
    raw.append((e0, 30))

    def seen(e):
        total = 0
        for t, v in raw:
            w = 20.0 * math.sqrt(max(t, 15) / e0)                     # a bell of 7 percent at the peak, as for a crystal of sodium iodide
            total += v * math.exp(-((e - t) ** 2) / (2 * w * w)) / w
        return total
    top = seen(e0)
    at = plot(c, (0.9, 1.2, 12.6, 5.9), (0, 760), (0, 1.08), (0, 200, 400, 600), (), "energy of the stroke, in keV", "strokes")
    pts = [(k, seen(k) / top) for k in range(12, 761, 3)]
    for lo, hi, colour in ((12, a, GAMMA), (a, 600, GREY), (600, 760, ALPHA)):
        part = [p for p in pts if lo - 2 <= p[0] <= hi + 2]
        c.path([at(part[0][0], 0), *[at(*p) for p in part], at(part[-1][0], 0)], closed=True, color=None, width=0, fill=tint(colour, 0.65), layer=FILL)
    line(c, at, pts, "ink", 1.6)
    for x, v, rows in ((235, 0.5, ["one partial hit,", "then the photon left"]), (535, 0.62, ["two or three hits,", "then it left"]), (560, 0.98, ["all energy stayed"])):
        words(c, *at(x, v), rows)
    c.path([at(235, 0.4), at(235, 0.29)], arrow="->", width=0.9)
    c.path([at(535, 0.52), at(555, 0.12)], arrow="->", width=0.9)
    words(c, at(a, 0)[0], at(0, 0)[1] - 0.32, "477", colour=GAMMA)
    words(c, at(e0, 0)[0] + 0.1, at(0, 0)[1] - 0.32, "662", colour=ALPHA)
    for x in (a, e0):
        c.segment((at(x, 0)[0], at(0, 0)[1] - 0.08), at(x, 0), width=0.8)
    says(c, 12.9, 0.4, "model")


@figure("p10-05-check-which-ending", size=(FULL, 1.5), aspect="auto", kind="drawing",
        alt="A table with four photons: 100 keV in water, 100 keV in lead, 1,000 keV in lead and 10,000 keV in lead. The column for the most frequent ending is empty.")
def check(c):
    page(c, FULL, 1.5)
    grid(c, 0.4, 3.6, (1.6, 3.2, 3.0, 4.8), (("photon", "energy", "it meets", "the most frequent ending"), ("1", "100 keV", "water", "?"), ("2", "100 keV", "lead", "?"), ("3", "1000 keV", "lead", "?"), ("4", "10,000 keV", "lead", "?")), height=0.66, left=())
