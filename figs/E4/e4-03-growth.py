"""E4, Chapter 3: seeds, growth and the size of crystals. All pictures are drawings and no picture is a photograph."""

from _e4_gst import (
    BACK,
    BAD,
    FILL,
    FULL,
    GREY,
    INK,
    KFELDSPAR,
    MARK,
    MELT,
    MICA,
    OLIVINE,
    PALE,
    PLAGIOCLASE,
    QUARTZ,
    WATER,
    Plot,
    bold,
    card,
    cross,
    figure,
    grains,
    lines,
    math,
    np,
    page,
    rect,
    tint,
    way,
    words,
)

COLOURS = "real"


def bell(x, top, left, right):
    """A hump without a scale: 0 at x = 0, its top at top, with two widths."""
    x = np.asarray(x, float)
    return np.where(x < top, np.exp(-((x - top) / left) ** 2), np.exp(-((x - top) / right) ** 2))


@figure("e4-03-seeds-and-growth", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A sketch without numbers. To the right the melt is cooled further below the melting point. The curve for growth rises first and has its top at a small cooling. The curve for seeds stays near zero at first and has its top much further right. A zone on the left is marked few seeds and good growth, a zone further right many seeds.")
def seeds_and_growth(c):
    """E4, Chapter 3, fig:gst-seeds."""
    page(c, FULL, 2.6)
    p = Plot(c, (0.6, 0.95, 13.0, 5.75), (0, 10), (0, 1.12))

    def growth(x):
        return bell(x, 2.9, 1.7, 3.0) - bell(0, 2.9, 1.7, 3.0) * np.exp(-np.asarray(x, float))

    def seeds(x):
        return 0.86 * bell(x, 6.6, 1.35, 1.7)

    assert abs(growth(0.0)) < 1e-9 and seeds(2.4) < 0.01 * growth(2.4)
    p.room(1.3, 3.5, OLIVINE, 0.88)
    p.room(5.8, 7.8, MELT, 0.88)
    p.curve(growth, color=OLIVINE, width=1.8)
    p.curve(seeds, color=MELT, width=1.8, dash="dashed")
    p.axes()
    words(c, *p.at(2.4, 1.24), "few seeds, good growth")
    words(c, *p.at(6.8, 1.24), "many seeds")
    p.text(3.6, 1.05, "growth of a crystal", color=OLIVINE, pos="right")
    p.text(8.0, 0.72, "birth of new seeds", color=MELT, pos="right")
    words(c, 0.6, 6.35, "speed", pos="right")
    words(c, 0.6, 0.55, "melting point", pos="right")
    way(c, (5.0, 0.55), (8.4, 0.55), color=GREY)
    words(c, 8.6, 0.55, "cooled further below it", pos="right")
    words(c, 13.3, 0.12, "a sketch, not to scale", pos="left", color=GREY)


PAINT = {"Kfs": tint(KFELDSPAR, 0.25), "pl": tint(PLAGIOCLASE, 0.55), "qz": QUARTZ, "mi": tint(MICA, 0.15)}


def rock(c, x0, y0, x1, y1, n, seed, width):
    """n grains of four kinds that fill the box."""
    cells = grains(x0, y0, x1, y1, n, seed, rounds=2)
    rng = np.random.default_rng(seed + 100)                     # not the numbers that placed the grains
    count = [round(p * len(cells)) for p in (0.32, 0.27, 0.32)]   # the same recipe for both pictures
    kinds = rng.permutation(np.repeat(list(PAINT), [*count, len(cells) - sum(count)]))
    for q, k in zip(cells, kinds, strict=True):
        c.polygon(q, fill=PAINT[k], color=INK if width > 0.5 else GREY, width=width, layer=BACK)
    return list(zip(kinds, cells, strict=True))


@figure("e4-03-granite-and-lava", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two drawings of the same size, each about two centimetres wide. Left, a granite of about twenty large grains of feldspar, quartz and mica. Right, a lava of the same melt with a crowd of tiny grains and four larger crystals with straight edges among them.")
def granite_and_lava(c):
    """E4, Chapter 3, fig:gst-granite-and-lava."""
    page(c, FULL, 3.0)
    side, y0 = 6.3, 1.0
    left = rock(c, 0.2, y0, 0.2 + side, y0 + 5.7, 22, 6, 0.9)
    for k, q in left:
        m = np.mean(q, axis=0)
        if k != "mi" and 0.6 < m[0] < 6.1 and 1.3 < m[1] < 6.4:
            words(c, *m, k)
    x0 = 13.26 - side
    right = rock(c, x0, y0, x0 + side, y0 + 5.7, 1500, 8, 0.25)
    assert len(left) == 22 and len(right) > 1400
    for x, y, long, wide, turn, k in ((8.6, 5.2, 1.5, 0.95, 0.5, "Kfs"), (11.6, 4.5, 1.35, 0.8, 2.3, "pl"), (9.3, 2.5, 1.2, 0.8, 1.2, "pl"), (12.0, 2.0, 0.9, 0.7, 0.2, "qz")):
        u, v = np.array([math.cos(turn), math.sin(turn)]), np.array([-math.sin(turn), math.cos(turn)])
        shape = ((-0.38, -0.5), (0.5, -0.5), (0.5, 0.2), (0.38, 0.5), (-0.5, 0.5), (-0.5, -0.2))
        c.polygon([tuple(np.array([x, y]) + s * long * u + t * wide * v) for s, t in shape], fill=PAINT[k], color=INK, width=1.1, layer=MARK)
        words(c, x, y, k)
    for x in (0.2, x0):
        rect(c, x, y0, x + side, y0 + 5.7, color=INK, width=1.1)
    bold(c, 0.2, 7.2, "cooled slowly", pos="right")
    bold(c, x0, 7.2, "cooled fast", pos="right")
    c.segment((0.2, 0.5), (0.2 + side / 4, 0.5), color=INK, width=1.6)
    words(c, 0.4 + side / 4, 0.5, "5 mm, in both pictures", pos="right")
    words(c, 13.26, 0.5, "drawings, not photographs", pos="left", color=GREY)


def cup(c, x, needles, level=1.35):
    """A clear plastic cup with a finger of solution and needles from the wall and the bottom."""
    low, high, y0, y1 = 1.75, 2.3, 1.2, 5.6

    def half(y):
        return low + (high - low) * (y - y0) / (y1 - y0)

    top = y0 + level
    c.polygon([(x - low, y0), (x + low, y0), (x + half(top), top), (x - half(top), top)], fill=tint(WATER, 0.82), color=None, layer=BACK)
    c.segment((x - half(top), top), (x + half(top), top), color=WATER, width=1.0)
    c.path([(x - high, y1), (x - low, y0), (x + low, y0), (x + high, y1)], color=INK, width=1.6)
    c.segment((x - high - 0.1, y1), (x + high + 0.1, y1), color=GREY, width=1.0)
    for u, long, wide, turn in needles:
        a = math.radians(turn)
        p = np.array([x + u, y0 + 0.06])
        d, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        q = [p - wide * n / 2, p + d * (long - wide) - wide * n / 2, p + d * long, p + d * (long - wide) + wide * n / 2, p + wide * n / 2]
        assert all(abs(v[0] - x) < half(max(v[1], y0)) and v[1] < top for v in q), (u, long, turn)
        c.polygon([tuple(v) for v in q], fill="white", color=INK, width=0.9 if wide > 0.08 else 0.5, layer=MARK)


@figure("e4-03-after-two-days", size=(FULL, 2.7), aspect="auto", kind="apparatus",
        alt="Two clear plastic cups with a finger of solution. In the left one, the fast cup, stand very many fine short needles on the bottom. In the right one, the slow cup, stand five long and thick needles. Both hold the same mass of crystals.")
def after_two_days(c):
    """E4, Chapter 3, fig:gst-after-two-days."""
    page(c, FULL, 2.7)
    rng = np.random.default_rng(4)
    many = [(u, 0.38 * rng.uniform(0.8, 1.2), 0.061, rng.uniform(35, 145)) for u in np.linspace(-1.42, 1.42, 85)]
    few = [(-1.35, 1.15, 0.13, 65), (-0.5, 1.2, 0.14, 118), (0.05, 1.7, 0.15, 42), (1.45, 1.35, 0.14, 128), (0.62, 0.95, 0.13, 100)]
    mass = [sum(long * wide**2 for _, long, wide, _ in needles) for needles in (many, few)]
    assert abs(mass[0] / mass[1] - 1) < 0.05, mass              # the same mass in both cups
    cup(c, 3.2, many)
    cup(c, 10.2, few)
    bold(c, 3.2, 6.3, "fast cup")
    bold(c, 10.2, 6.3, "slow cup")
    words(c, 3.2, 0.65, "many fine needles")
    words(c, 10.2, 0.65, "a few long needles")
    words(c, 6.7, 3.9, "the same mass")
    words(c, 6.7, 3.45, "of crystals")
    words(c, 6.7, 0.12, "a drawing of what we expect", color=GREY)


def crystal(c, x, y, long, wide, color=PLAGIOCLASE):
    """A lying crystal with its left end at x."""
    c.polygon([(x, y), (x + long - 0.4, y), (x + long, y + wide / 2), (x + long - 0.4, y + wide), (x, y + wide)], fill=tint(color, 0.55), color=INK, width=1.1, layer=FILL)


@figure("e4-03-error-the-stone-grew-old", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two cards. Left, with a red cross: a ruler under a crystal has marks for years in place of centimetres, as if its length were its age. Right: two crystals of the same length, one grown fast in a short time and one grown slowly in a long time, and the line size is speed times time.")
def grew_old(c):
    """E4, Chapter 3, fig:gst-error-old."""
    page(c, FULL, 2.7)
    card(c, 0.1, 0.1, 6.5, 6.75, color=BAD)
    card(c, 6.95, 0.1, 13.36, 6.75, color="muted")
    bold(c, 3.3, 6.25, "a ruler is a clock")
    crystal(c, 0.8, 3.65, 4.8, 1.2)
    rect(c, 0.6, 2.45, 6.1, 3.35, color=INK, fill="#FEF3C7")
    for k in range(26):
        x = 0.8 + 0.2 * k
        c.segment((x, 3.35), (x, 3.35 - (0.3 if k % 5 == 0 else 0.16)), color=INK, width=0.8, layer=MARK)
    for k, n in enumerate(("0", "1", "2", "3", "4", "5")):
        words(c, 0.8 + k, 2.78, n)
    words(c, 3.3, 2.05, "million years?")
    cross(c, 5.75, 5.3)
    words(c, 3.3, 0.9, "large, so it must be old")
    bold(c, 10.15, 6.25, "size = speed × time")
    for y, speed, time, arrow, clock in ((4.0, "fast", "a short time", 2.6, 0.2), (1.6, "slowly", "a long time", 0.7, 0.92)):
        crystal(c, 7.35, y, 3.0, 0.8)
        way(c, (7.45, y - 0.35), (7.45 + arrow, y - 0.35), color=OLIVINE, width=1.8)
        words(c, 7.35, y + 1.15, f"grew {speed}", pos="right")
        x0, y0, r = 11.85, y + 0.35, 0.62
        c.circle((x0, y0), r, color=INK, fill="white", width=1.1, layer=FILL)
        t = np.radians(90 - np.linspace(0, 360 * clock, 40))
        c.polygon([(x0, y0), *zip(x0 + r * np.cos(t), y0 + r * np.sin(t), strict=True)], fill=tint(MELT, 0.5), color=INK, width=0.7, layer=MARK)
        words(c, x0, y - 0.62, time)
    c.segment((7.35, 3.05), (13.0, 3.05), color=PALE, width=0.7)
    lines(c, 10.15, 0.45, ["the same length, two ages"], pos="center", color=GREY)
