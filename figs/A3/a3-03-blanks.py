"""A3, Chapter 3, opening and Section 1: the report, three views, twenty blanks, the hill, the line, many tests."""

from _a3_03 import (
    ANALYTE,
    BLANK,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    LINE,
    MB,
    SB,
    TWENTY,
    Plot,
    Z,
    above,
    card,
    figure,
    hill,
    math,
    model,
    np,
    page,
    rect,
    tail,
    tint,
    words,
)


def glass(c, x, y, w, h, water, level=0.86, pale=0.9):
    """A cup from the side: a little wider at the top, with water up to a share of its height."""
    d = 0.09 * w
    at = lambda t: (x - w / 2 + d * (1 - t), x + w / 2 - d * (1 - t))
    c.polygon([(at(0)[0], y), (at(0)[1], y), (at(level)[1], y + level * h), (at(level)[0], y + level * h)], fill=tint(water, pale), color=None)
    c.path([(at(1)[0], y + h), (at(0)[0], y), (at(0)[1], y), (at(1)[1], y + h)], color=INK, width=1.2)
    c.segment((at(level)[0], y + level * h), (at(level)[1], y + level * h), color=GREY, width=0.8)


def spread(rng, box, count, apart, keep=()):
    """Places of chance in a box, at least so far apart."""
    out, (x0, y0, x1, y1) = list(keep), box
    for _ in range(20000):
        q = rng.uniform((x0, y0), (x1, y1))
        if all(math.hypot(q[0] - a, q[1] - b) > apart for a, b in out):
            out.append((float(q[0]), float(q[1])))
            if len(out) - len(keep) == count:
                return out[len(keep):]
    raise AssertionError("no room")


@figure("a3-03-opening-not-detected", size=(FULL, 2.6), kind="drawing",
        alt="Left a sheet of paper, the report of a laboratory about tap water, with three lines: iron 0.12 milligrams in a litre, copper 40 micrograms in a litre, manganese not detected. The last line has a frame and a question mark. Right a glass of water with four blue particles in it.")
def opening(c):
    page(c, FULL, 2.6)
    rect(c, 0.5, 0.35, 8.3, 6.25, "white", GREY, 1.0)
    words(c, 0.9, 5.75, r"\textbf{Your tap water}", pos="right")
    c.segment((0.9, 5.35), (7.9, 5.35), color=GREY, width=0.6)
    for y, a, b in ((4.6, "iron", "0.12 mg/L"), (3.7, "copper", "40 µg/L"), (2.6, "manganese", r"\textit{not detected}")):
        words(c, 0.95, y, a, pos="right")
        words(c, 4.3, y, b, pos="right")
    c.rounded_rect(0.7, 2.15, 7.35, 3.05, 0.12, color=DISTURB, width=1.4)
    words(c, 7.8, 2.6, r"\textbf{?}", DISTURB)
    for y in (1.6, 1.25, 0.9):
        c.segment((0.95, y), (7.6 if y > 1 else 4.4, y), color=tint(GREY, 0.6), width=0.7)
    glass(c, 11.0, 0.55, 3.4, 5.0, ANALYTE, 0.84)
    for x, y in ((10.2, 1.5), (11.7, 2.3), (10.75, 3.2), (11.55, 4.1)):
        c.circle((x, y), 0.13, fill=ANALYTE, color=None)
    c.path(((7.35, 2.45), (8.6, 2.2), (9.75, 2.3)), color=DISTURB, width=1.2, arrow="->")
    model(c, 13.3, 6.2)


@figure("a3-03-three-views-limit", size=(FULL, 2.7), kind="three-views",
        alt="Three panels. Seen: a row of three cups of water, all of which look the same, with the words: which one? Particles: many small grey rings, the water, and among them three full blue dots, the trace. Symbols: two bell curves that overlap for the most part, a grey one called nothing and a blue one called a little.")
def views(c):
    page(c, FULL, 2.7)
    for x, said in ((2.2, "what you see"), (6.73, "the particles"), (11.2, "the readings")):
        words(c, x, 0.4, said)
    for x in (0.95, 2.25, 3.55):
        glass(c, x, 1.4, 1.1, 2.2, ANALYTE, 0.85, 0.94)
    c.segment((0.2, 1.4), (4.3, 1.4), color=GREY, width=1.0)
    words(c, 2.25, 4.5, "which one?")
    rng = np.random.default_rng(9)
    box = (4.95, 1.2, 8.5, 5.2)
    card(c, box[0] - 0.15, box[1] - 0.15, box[2] + 0.15, box[3] + 0.15, GREY, tint(ANALYTE, 0.96))
    trace = [(5.7, 4.3), (7.5, 2.0), (7.7, 4.4)]
    for x, y in spread(rng, (box[0] + 0.1, box[1] + 0.1, box[2] - 0.1, box[3] - 0.1), 95, 0.29, trace):
        c.circle((x, y), 0.1, fill="white", color=GREY, width=0.8)
    for x, y in trace:
        c.circle((x, y), 0.16, fill=ANALYTE, color=None)
    p = Plot(c, (9.2, 1.3, 13.2, 5.0), (33, 51), (0, 1.1))
    c.segment((9.2, 1.3), (13.2, 1.3), color=INK, width=0.8)
    hill(p, 40, 2, BLANK, dash="dashed")
    hill(p, 43, 2, ANALYTE)
    words(c, 10.0, 5.2, "nothing", GREY)
    words(c, 12.4, 4.9, "a little", ANALYTE)


@figure("a3-03-twenty-blank-readings", size=(FULL, 2.5), kind="graph",
        alt="Twenty hollow dots in the order in which they were read, scattered between 36.9 and 43.7 counts about a broken line at 40. The twelfth is filled orange and is the highest, with 43.7 counts.")
def twenty(c):
    page(c, FULL, 2.5)
    y = np.array(TWENTY)
    assert round(float(y.mean()), 1) == 39.9 and y.argmax() == 11 and (y > LINE).sum() == 1
    p = Plot(c, (1.3, 1.2, 13.2, 5.3), (0, 21), (34, 46))
    p.axes((1, 5, 10, 15, 20), (34, 37, 40, 43, 46), "number of the blank", "reading, counts")
    p.level(MB)
    k = np.arange(1, 21)
    p.dots(np.delete(k, 11), np.delete(y, 11), 3.0, BLANK, hollow=True)
    p.dots((12,), (43.7,), 3.6, DISTURB)
    p.text(12.5, 44.0, "the highest, 43.7", DISTURB, pos="right")
    model(c, 13.3, 6.0)


@figure("a3-03-blank-as-a-hill", size=(FULL, 2.7), kind="graph",
        alt="A histogram of two thousand blanks from 33 to 47 counts, highest at 40, with a grey bell curve over it. Below the axis three marks above the mean: one standard deviation at 42, two at 44, three at 46.")
def heap(c):
    page(c, FULL, 2.7)
    r = np.random.default_rng(12).normal(MB, SB, 2000)
    edges = np.arange(32, 48.01, 0.5)
    n, _ = np.histogram(r, edges)
    assert abs(r.mean() - 40) < 0.1 and abs(r.std() - 2) < 0.06
    top = 2000 * 0.5 / (SB * math.sqrt(2 * math.pi))
    p = Plot(c, (1.4, 1.2, 13.2, 5.7), (32, 48), (0, 240))
    p.axes(range(32, 49, 2), (0, 50, 100, 150, 200), "reading, counts", "number of blanks")
    for a, k in zip(edges, n, strict=False):
        if k:
            (x0, y0), (x1, y1) = p.at(a, 0), p.at(a + 0.5, float(k))
            rect(c, x0, y0, x1, y1, tint(BLANK, 0.7), "white", 0.6)
    x = np.linspace(32, 48, 160)
    p.points(x, top * np.exp(-((x - MB) ** 2) / (2 * SB**2)), INK, 2.0)
    p.upright(MB, 0, 222)
    p.text(MB, 232, r"$\bar y_\mathrm{B}$")
    for k in (1, 2, 3):
        h = 222 - 52 * (k - 1)
        p.upright(MB + k * SB, 0, h)
        p.text(MB + k * SB, h + 10, r"$+1\,s$" if k == 1 else rf"$+{k}\,s$")
    model(c, 13.3, 6.4, "simulated")


@figure("a3-03-line-and-false-alarms", size=(FULL, 2.4), kind="graph",
        alt="Two panels with the same bell curve about 40 counts. Left a line stands at 43.3 counts, and the tail above it is hatched: 5 percent of the blanks are false alarms. Right the line stands at 46 counts, and no tail can be seen above it: 0.135 percent.")
def alarms(c):
    page(c, FULL, 2.4)
    assert abs(above(Z) - 0.05) < 1e-12 and round(100 * above(3), 3) == 0.135
    for x0, at, k, share, place in ((0.4, LINE, "43.3", "5 percent", 45.6), (7.1, 46.0, "46.0", "0.135 percent", 46.3)):
        p = Plot(c, (x0, 1.15, x0 + 6.0, 4.6), (33, 49), (0, 1.12))
        p.axes((34, 37, 40, 43, 46), (), "reading, counts", "", left=False)
        hill(p, MB, SB, BLANK)
        tail(p, MB, SB, at, 49, DISTURB)
        p.upright(at, 0, 0.98, INK, 1.8, "solid")
        p.text(at, 1.08, f"line, {k}")
        if at < 45:
            p.text(place, 0.42, share, DISTURB, pos="center")
            c.arrow(p.at(45.4, 0.34), p.at(44.2, 0.1), color=DISTURB, width=1.0)
        else:
            p.text(46.2, 0.42, "0.135", DISTURB, pos="right")
            p.text(46.2, 0.27, "percent", DISTURB, pos="right")
    model(c, 13.3, 5.7)


@figure("a3-03-many-tests-many-alarms", size=(FULL, 2.7), kind="graph",
        alt="The chance of at least one false alarm, in percent, against the number of clean samples from 0 to 60. The upper points start at 5 percent, are at 40 for ten samples, 64 for twenty and 90 for forty-five, and come near 100. The lower points stay below 8 percent.")
def many(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.3, 1.2, 12.9, 5.8), (0, 61), (0, 100))
    p.axes(range(0, 61, 10), (0, 25, 50, 75, 100), "number of clean samples", "chance of a false alarm, percent", grid=True)
    k = np.arange(1, 61)
    high, low = 100 * (1 - (1 - above(Z)) ** k), 100 * (1 - (1 - above(3)) ** k)
    assert [round(float(high[n - 1])) for n in (5, 10, 14, 20, 45, 60)] == [23, 40, 51, 64, 90, 95]
    assert round(float(low[19]), 1) == 2.7 and round(float(low[59]), 1) == 7.8
    p.dots(k, high, 1.7, DISTURB)
    p.dots(k, low, 1.7, GREY, hollow=True)
    p.text(24, 62, r"line at $1.645\,s_\mathrm{B}$", DISTURB, pos="right")
    p.text(24, 14, r"line at $3\,s_\mathrm{B}$", GREY, pos="right")


@figure("a3-03-check-over-the-line", size=(FULL, 2.6), kind="graph",
        alt="Four panels A to D with eight dots each. A broken line is the mean of the blanks and a full line the critical level. A: all dots lie about the broken line. B: one dot lies above the full line and the others about the broken line. C: seven of eight dots lie above the full line. D: all eight dots lie above the broken line, and three of them above the full line.")
def check(c):
    page(c, FULL, 2.6)
    rows = {
        "A": (39.1, 41.8, 40.3, 37.6, 42.2, 38.9, 40.9, 39.4),
        "B": (40.6, 38.2, 41.5, 39.7, 44.6, 40.1, 37.9, 41.0),
        "C": (46.1, 44.3, 48.0, 45.2, 42.7, 47.1, 44.9, 46.5),
        "D": (42.4, 43.9, 41.2, 42.9, 44.7, 41.8, 43.8, 42.1),
    }
    over = {k: sum(v > LINE for v in y) for k, y in rows.items()}
    assert over == {"A": 0, "B": 1, "C": 7, "D": 3} and min(rows["D"]) > MB
    for j, (name, y) in enumerate(rows.items()):
        x0 = 0.95 + 3.15 * j
        p = Plot(c, (x0, 0.95, x0 + 2.9, 5.4), (0, 9), (36, 49))
        p.axes((), (36, 40, 44, 48) if j == 0 else (), "", "")
        p.level(MB)
        p.level(LINE, color=INK, width=1.6, dash="solid")
        p.dots(range(1, 9), y, 2.8, ANALYTE)
        words(c, x0 + 1.45, 5.75, rf"\textbf{{{name}}}")
    words(c, 0.1, 6.25, "counts", pos="right")
    words(c, 7.0, 0.45, "eight readings in each panel", size=FINE)
    model(c, 13.3, 6.25)
