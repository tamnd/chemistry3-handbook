"""E4, Chapter 4: the figures with the melting map of diopside and anorthite."""

from _e4_01 import (
    BACK,
    GREY,
    LINE,
    MAIN,
    MARK,
    MELT,
    STONE,
    WRONG,
    arrow,
    cross,
    lead,
    left,
    mark,
    page,
    ring,
    says,
    tint,
    words,
)
from _e4_04 import (
    ENDS,
    LOWEST,
    MEASURED_LOW,
    PLAGIOCLASE,
    PYROXENE,
    area,
    cut_corners,
    disc,
    grain,
    grains,
    lever,
    liquidus,
    melting_map,
    shrink,
    table,
)
from chb.figlib import FULL, figure

ROCK_20 = 20


@figure("e4-04-two-lines-that-meet", size=(FULL, 3.58), aspect="auto", kind="graph",
        alt="The melting map of diopside and anorthite. A line falls from 1395 degrees at pure diopside, another from 1557 degrees at pure anorthite. They meet at 1337 degrees and 36 percent. Above them all is melt, below the level line all is crystal, and between are crystals and melt. A cross at 1270 degrees and 42 percent is the lowest point that was measured.")
def lines(c):
    """E4, Chapter 4, fig:fdr-lines."""
    page(c, FULL, 3.58)
    at = melting_map(c, (1.7, 1.75, 11.9, 7.95), ts=(1250, 1580), tticks=(1250, 1300, 1350, 1400, 1450, 1500, 1550), fields=True)
    words(c, *at(20, 1520), "all melt", colour=MELT)
    left(c, *at(2.5, 1313), "diopside and melt", colour=PYROXENE)
    lead(c, at(9, 1322), at(9, 1352))
    words(c, *at(77, 1385), "anorthite and melt", colour=PLAGIOCLASE)
    words(c, *at(18, 1278), "all crystals")
    mark(c, *at(*LOWEST), r=0.1)
    x, y = at(*LOWEST)
    words(c, x + 0.3, y + 1.45, "1337 °C, 36 \\%")
    lead(c, (x + 0.2, y + 1.22), (x + 0.03, y + 0.14))
    left(c, *at(2.5, ENDS["diopside"] + 11), "1395 °C")
    left(c, 11.98, at(0, ENDS["anorthite"])[1], "1557 °C")
    words(c, *at(43, 1465), "model")
    lead(c, at(48.8, 1463), at(61, liquidus(61) + 1))
    lead(c, at(37.2, 1461), at(14, liquidus(14) + 2))
    cross(c, *at(*MEASURED_LOW), 0.13)
    left(c, at(46, 0)[0], at(0, MEASURED_LOW[1])[1], "measured, Bowen 1915: 1270 °C, 42 \\%", colour=WRONG)
    says(c, 13.35, 0.35, "computed with an ideal melt; cross measured")


def slice_of(c, x, y, r, share, seed=21):
    """A thin section of a rock with 20 percent of anorthite. share is the share of melt."""
    circle = disc(x, y, r)
    cells = grains(circle, 0.62 * r / 1.45, seed)
    whole = sum(area(p) for p in cells)
    # the grains of anorthite: spread over the slice, until they have a fifth of the area
    an, got = set(), 0.0
    for k in sorted(range(len(cells)), key=lambda k: (k * 7) % 23):
        if got < 0.2 * whole and got + area(cells[k]) < 0.225 * whole:
            an.add(k)
            got += area(cells[k])
    if share == 0:
        for k, p in enumerate(cells):
            grain(c, p, PLAGIOCLASE if k in an else PYROXENE, 0.62 if k in an else 0.45, 0.8)
        return got / whole
    c.path(circle, closed=True, color=None, width=0, fill=tint(MELT, 0.25), layer=BACK)
    left_over = [cut_corners(p, 0.18, 2) for k, p in enumerate(cells) if k not in an]
    k = ((1 - share) * whole / sum(area(p) for p in left_over)) ** 0.5 if share < 1 else 0
    for p in left_over if share < 1 else []:
        grain(c, shrink(p, k), PYROXENE, 0.45, 0.8)
    return k * k * sum(area(p) for p in left_over) / whole


@figure("e4-04-thin-section-row", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four round slices of one rock. At 1300 degrees only brown grains of diopside and blue grains of anorthite. At 1337 degrees more than half is orange melt, and only diopside is left. At 1355 degrees three quarters are melt and the grains are small. At 1370 degrees all is melt.")
def slices(c):
    """E4, Chapter 4, fig:fdr-slices."""
    page(c, FULL, 3.0)
    r = 1.45
    ends = lever(LOWEST[1] + 1e-6, ROCK_20)[0]
    for i, (t, share, what) in enumerate(((1300, 0, "no melt"), (1337, ends, "56 \\% melt"), (1355, lever(1355, ROCK_20)[0], "77 \\% melt"), (1370, 1, "all melt"))):
        x = 1.75 + 3.32 * i
        seen = slice_of(c, x, 3.65, r, share)
        assert abs(seen - (0.2 if share == 0 else 1 - share)) < 0.03
        c.circle((x, 3.65), r, color=LINE, width=1.8, layer=MARK)
        words(c, x, 5.55, f"{t} °C")
        words(c, x, 1.8, what, colour=MELT if share else "ink")
        if i < 3:
            arrow(c, (x + 1.42, 5.55), (x + 1.92, 5.55), width=1.6)
    words(c, 6.73, 6.75, "one rock with 20 percent of anorthite, from cold to hot")
    for x, t, colour, k in ((0.35, "diopside", PYROXENE, 0.45), (3.0, "anorthite", PLAGIOCLASE, 0.62), (5.75, "melt", MELT, 0.25)):
        c.polygon([(x, 0.95), (x + 0.4, 0.95), (x + 0.4, 1.25), (x, 1.25)], fill=tint(colour, k), color=colour, width=0.8, layer=MAIN)
        left(c, x + 0.55, 1.1, t)
    says(c, 13.35, 0.35, "drawn with the shares of the model")


@figure("e4-04-lever-on-a-line", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="The melting map with an upright line at 20 percent of anorthite and a level line at 1350 degrees. The level line is a lever: at the left end the crystals with 0 percent, at the right end the melt with 28.9 percent, and the pivot at the rock with 20 percent. The share of melt is 0.69.")
def lever_moves(c):
    """E4, Chapter 4, fig:fdr-lever-moves."""
    page(c, FULL, 3.4)
    at = melting_map(c, (1.7, 1.75, 12.6, 7.5), ts=(1300, 1450), tticks=(1300, 1350, 1400, 1450))
    share, melt, _ = lever(1350, ROCK_20)
    c.segment(at(ROCK_20, 1300), at(ROCK_20, 1441), color=GREY, width=1.1, dash="dashed")
    a, p, b = at(0, 1350), at(ROCK_20, 1350), at(melt, 1350)
    c.segment(a, p, color=MELT, width=4.0, layer=MARK)
    c.segment(p, b, color=PYROXENE, width=4.0, layer=MARK)
    c.polygon([p, (p[0] - 0.2, p[1] - 0.36), (p[0] + 0.2, p[1] - 0.36)], fill=tint(STONE, 0.2), color=LINE, width=1.0, layer=MARK)
    c.circle(a, 0.12, fill=PYROXENE, color=PYROXENE, width=0.6, layer=MARK)
    c.circle(b, 0.12, fill=MELT, color=MELT, width=0.6, layer=MARK)
    left(c, a[0] + 0.15, a[1] + 0.35, "crystals: 0 \\%", colour=PYROXENE)
    words(c, *at(34.5, 1391), "melt: 28.9 \\%", colour=MELT)
    lead(c, at(34, 1386), (b[0] + 0.05, b[1] + 0.13))
    words(c, p[0], at(0, 1450)[1] + 0.05, "rock: 20 \\%")
    left(c, *at(52, 1360), ["share of melt", "= 20 : 28.9 = 0.69"], line=0.45)
    words(c, *at(40, 1425), "all melt", colour=GREY)
    says(c, 13.35, 0.35, "computed, model")
    assert abs(share - 20 / 28.9) < 0.002


@figure("e4-04-melt-by-numbers", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table for a rock with 20 percent of anorthite. At 1337 degrees the share of melt is 0.56, with 35.8 percent of anorthite. At 1345 degrees 0.64 and 31.5. At 1350 degrees 0.69 and 28.9. At 1360 degrees 0.86 and 23.3. At 1366 degrees 1.00 and 20.0, and no crystals are left.")
def numbers(c):
    """E4, Chapter 4, fig:fdr-numbers."""
    page(c, FULL, 2.2)
    rows = []
    for t in (LOWEST[1] + 1e-6, 1345, 1350, 1360, liquidus(ROCK_20) + 1e-6):
        share, melt, crystals = lever(t, ROCK_20)
        rows.append((f"{t:.0f} °C", f"{share:.2f}", f"{melt:.1f} \\%", crystals or "none"))
    assert [r[1] for r in rows] == ["0.56", "0.64", "0.69", "0.86", "1.00"]
    words(c, 6.73, 5.2, "a rock with 20 percent of anorthite")
    y0 = table(c, 0.4, 4.85, (2.7, 3.2, 3.9, 2.85), 0.62, ("temperature", "share of melt $F$", "anorthite in the melt", "crystals left"), rows)
    assert y0 > 0.8
    says(c, 13.35, 0.4, "computed, model")


def grid(c, at, us, vs, u=(0, 100), v=(1300, 1580), every=1):
    for k in us:
        c.segment(at(k, v[0]), at(k, v[1]), color="light", width=0.9 if k % (2 * every) == 0 else 0.5, layer=BACK)
    for k in vs:
        c.segment(at(u[0], k), at(u[1], k), color="light", width=0.9 if k % 50 == 0 else 0.5, layer=BACK)


@figure("e4-04-check-use-the-lever", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="The melting map with a grid of 10 percent and 50 degrees. An open ring marks a new rock at 60 percent of anorthite and 1400 degrees.")
def check(c):
    """E4, Chapter 4, fig:fdr-check-lever."""
    page(c, FULL, 3.3)
    at = melting_map(c, (1.7, 1.75, 12.6, 7.2))
    grid(c, at, range(10, 101, 10), range(1350, 1580, 50), every=10)
    ring(c, *at(60, 1400), r=0.12)
    words(c, at(60, 0)[0], at(0, 1400)[1] - 0.38, "new rock")
    says(c, 13.35, 0.35, "model; the rock is invented")


@figure("e4-04-map-for-a-ruler", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="The melting map from 1300 to 1450 degrees with a fine grid: a line for each 5 percent and each 10 degrees. Only the axes have words. A note says that the right line goes on to 1557 degrees.")
def ruler(c):
    """E4, Chapter 4, fig:fdr-ruler-map."""
    page(c, FULL, 3.55)
    at = melting_map(c, (1.55, 1.6, 12.95, 7.85), ts=(1300, 1450), tticks=tuple(range(1300, 1451, 50)), xticks=tuple(range(0, 101, 10)), width=1.4)
    grid(c, at, range(5, 101, 5), range(1310, 1451, 10), v=(1300, 1450), every=5)
    words(c, 10.2, 8.2, "the right line goes on to 1557 °C", colour="mutedtext")
    says(c, 13.35, 0.3, "computed, model")


@figure("e4-04-problem-one-diagram", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="The melting map with three open rings. P at 30 percent and 1340 degrees, Q at 80 percent and 1450 degrees, R at 20 percent and 1300 degrees.")
def problem(c):
    """E4, Chapter 4, fig:fdr-problem-map."""
    page(c, FULL, 3.3)
    at = melting_map(c, (1.7, 1.75, 12.6, 7.2), ts=(1280, 1480), tticks=(1300, 1350, 1400, 1450))
    for name, w, t, dx, dy in (("P", 30, 1340, 0, 0.75), ("Q", 80, 1450, 0.3, 0), ("R", 20, 1300, 0.3, 0)):
        x, y = at(w, t)
        ring(c, x, y, r=0.085)
        words(c, x + dx, y + dy, name)
        if dy:
            lead(c, (x, y + dy - 0.2), (x, y + 0.1))
    says(c, 13.35, 0.35, "model; the rocks are invented")
