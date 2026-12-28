"""E4, Chapter 11: two wrong ideas, the hill with three springs, and the summary."""

from _e4_gwt import (
    BACK,
    BROWN,
    CLAY,
    FULL,
    GAS,
    GREY,
    INK,
    LEAF,
    MARK,
    PALE,
    ROCK,
    SOIL,
    WATER,
    W,
    card,
    cross,
    crystal,
    curtain,
    figure,
    gas,
    joints,
    lines,
    np,
    page,
    rect,
    smooth,
    tint,
    tree,
    waves,
    way,
    words,
)

HALF = 6.4


@figure("e4-11-error-only-drying-makes-stone", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Left, crossed out: a puddle that dries, with water going up and a white crust left behind. Right: a closed bottle, still full to the old mark, with crystals of calcite on its wall and gas above the water.")
def drying(c):
    """E4, Chapter 11, fig:gwt-error-drying."""
    page(c, FULL, 2.8)
    rect(c, 0.4, 1.4, 6.3, 2.3, color=None, fill=tint(SOIL, 0.6), layer=BACK)
    c.polygon([(1.4, 2.3), (1.9, 1.95), (4.8, 1.95), (5.3, 2.3)], fill="white", color=GREY, width=1.0)
    c.polygon([(2.3, 2.15), (2.55, 1.97), (4.15, 1.97), (4.4, 2.15)], fill=tint(WATER, 0.4), color=WATER, width=0.8, layer=MARK)
    for x in (2.4, 3.35, 4.3):
        way(c, (x, 2.6), (x, 4.1), color=WATER, width=1.6)
    words(c, 3.35, 4.5, "water dries", color=WATER)
    cross(c, 3.35, 3.2, s=1.2)
    lines(c, 3.35, 0.95, ["a puddle as the only", "way to stone"], pos="center", step=0.5)
    x = 9.6
    wall = [(x - 1.3, 1.4), (x + 1.3, 1.4), (x + 1.3, 4.5), (x + 0.5, 5.35), (x + 0.5, 6.0), (x - 0.5, 6.0), (x - 0.5, 5.35), (x - 1.3, 4.5)]
    c.polygon([(x - 1.3, 1.4), (x + 1.3, 1.4), (x + 1.3, 4.5), (x + 0.8, 5.03), (x - 0.8, 5.03), (x - 1.3, 4.5)], fill=tint(WATER, 0.65), color=None)
    c.polygon(wall, fill=None, color=CLAY, width=1.6, layer=MARK)
    rect(c, x - 0.6, 6.0, x + 0.6, 6.4, color=CLAY, fill=tint(CLAY, 0.4), layer=MARK)
    waves(c, x - 0.8, x + 0.8, 5.03)
    for dx, y in ((-1.07, 1.65), (-0.6, 1.6), (0.1, 1.6), (0.75, 1.62), (1.05, 2.0), (-1.1, 2.4), (1.1, 3.1), (-1.1, 3.4)):
        crystal(c, x + dx, y, 0.2, k=0.3, layer=MARK)
    c.segment((x + 0.95, 5.03), (x + 1.7, 5.03), color=GREY, width=0.8, dash="dashed")
    lines(c, x + 1.8, 5.03, ["still full"])
    lines(c, x + 1.6, 3.0, ["stone on", "the wall"], color=BROWN)
    gas(c, x - 2.35, 6.1, 0.36)
    way(c, (x - 0.15, 5.65), (x - 1.9, 6.1), color=GAS, width=1.4, layer=MARK)
    lines(c, x, 0.95, ["the gas went,", "the water stayed"], pos="center", step=0.5)


def basin(c, x, name=""):
    """A sea in a hollow, with a river that comes in at the left."""
    c.polygon([(x, 1.25), (x, 5.2), (x + 0.9, 4.95), (x + 1.7, 3.0), (x + 4.6, 2.8), (x + 5.5, 4.6), (x + HALF, 4.75), (x + HALF, 1.25)], fill=ROCK, color=None, layer=BACK)
    c.polygon([(x + 0.98, 4.75), (x + 1.7, 3.0), (x + 4.6, 2.8), (x + 5.5, 4.6), (x + 5.55, 4.75)], fill=tint(WATER, 0.55), color=None)
    waves(c, x + 0.98, x + 5.55, 4.75)
    way(c, (x + 0.1, 5.95), (x + 1.6, 5.1), color=WATER, width=3.0)
    words(c, x + 0.9, 6.15, "rivers", pos="right", color=WATER)


@figure("e4-11-error-rivers-for-ever", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Left, crossed out: a sea with rivers that flow in and nothing that leaves. Right: the same sea with rivers in and three arrows out: sodium into salt, mud and basalt, calcium into shells and limestone, silica into the shells of diatoms.")
def rivers(c):
    """E4, Chapter 11, fig:gwt-error-rivers."""
    page(c, FULL, 2.75)
    basin(c, 0.2)
    cross(c, 3.4, 3.7, s=0.85)
    words(c, 3.4, 0.8, "all goes in, nothing leaves")
    x = W - 0.2 - HALF
    basin(c, x)
    for dx, name, color, out in ((1.75, "sodium", INK, ["salt, mud,", "basalt"]), (3.2, "calcium", BROWN, ["shells,", "limestone"]), (4.6, "silica", LEAF, ["shells of", "diatoms"])):
        words(c, x + dx, 4.2, name, color=color)
        way(c, (x + dx, 3.85), (x + dx, 2.35), color=color, width=2.0)
        lines(c, x + dx, 2.05, out, pos="center", step=0.44)
    words(c, x + HALF / 2, 0.8, "as much goes out as comes in")


@figure("e4-11-problem-a-hill-with-three-springs", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="An invented hill, cut open. It has granite on the left, limestone in the middle and beds of gypsum on the right. One spring leaves each rock. Nothing says which water belongs to which spring.")
def springs(c):
    """E4, Chapter 11, fig:gwt-three-springs."""
    page(c, FULL, 2.9)
    x = np.linspace(0.2, 13.26, 90)
    top = lambda u: float(np.interp(u, *zip((0, 2.6), (1.9, 2.75), (3.0, 3.7), (4.0, 5.2), (5.2, 6.0), (6.4, 6.0), (7.5, 5.1), (8.2, 4.35), (9.1, 4.15), (10.0, 3.3), (11.0, 2.55), (13.3, 2.4), strict=True)))  # noqa: E731
    line = smooth([(float(u), top(u)) for u in x[::6]] + [(13.26, top(13.26))], n=6)
    g, k0 = 4.4, 8.5
    rng = np.random.default_rng(4)
    rect(c, 0.2, 0.3, g, 7.3, color=None, fill="#E7D3D0", layer=BACK)
    for i, (u, v) in enumerate(rng.uniform((0.35, 0.45), (g - 0.1, 6.0), (260, 2))):
        c.circle((float(u), float(v)), 0.05, color=None, fill=INK if i % 2 else "#FFFFFF", layer=BACK)
    rect(c, g, 0.3, k0, 7.3, color=None, fill=tint(BROWN, 0.80), layer=BACK)
    joints(c, g, 0.3, k0, 6.2, bed=0.7, block=1.3, seed=6)
    rect(c, k0, 0.3, 13.26, 7.3, color=None, fill="#F3F0E8", layer=BACK)
    for k in range(18):
        c.segment((k0, 0.55 + 0.32 * k), (13.26, 0.55 + 0.32 * k), color="#B9B09A", width=0.7, layer=BACK)
    c.polygon(line + [(13.26, 7.4), (0.2, 7.4)], fill="white", color="white", width=1.0, layer=BACK)
    c.path(line, color=INK, width=1.6)
    for u in (g, k0):
        c.segment((u, 0.3), (u, top(u)), color=INK, width=0.9)
    for u in (5.0, 5.8, 6.6):
        tree(c, u, top(u), 0.9)
    for path, tx in (([(4.1, 5.0), (3.7, 3.7), (3.0, 3.0), (2.0, 2.8)], 1.5), ([(5.7, 5.7), (6.0, 4.9), (6.9, 4.4), (8.25, 4.32)], 9.2), ([(9.0, 3.9), (9.3, 3.1), (10.0, 2.75), (10.95, 2.6)], 11.9)):
        c.path(smooth(path), color=WATER, width=2.0, layer=MARK)
        c.circle(path[-1], 0.13, color=WATER, fill=WATER, layer=MARK)
        words(c, tx, path[-1][1] + 0.55, "a spring", color=WATER)
    for u, name, fill in ((2.4, "granite", "#E7D3D0"), (6.45, "limestone", tint(BROWN, 0.80)), (10.9, "gypsum", "#F3F0E8")):
        rect(c, u - 0.95, 0.75, u + 0.95, 1.25, color=None, fill=fill)
        words(c, u, 1.0, name)


STAGES = (["gas in"], ["stone into", "the water"], ["gas out"], ["stone back"])


@figure("e4-11-summary-gas-stone-index", size=(FULL, 3.4), aspect="auto", kind="story",
        alt="Four small pictures in a row and a line below them. Gas goes into the water in the soil: the index is far below zero. Stone goes into the water in the rock: the index climbs to near zero. Gas goes out at the door of the spring: the index jumps above zero. Stone comes back at the ledge: the index falls towards zero.")
def summary(c):
    """E4, Chapter 11, fig:gwt-summary."""
    page(c, FULL, 3.4)
    w, gap, lo, hi = 3.08, 0.247, 4.0, 8.35
    xs = [0.2 + k * (w + gap) for k in range(4)]
    for k, x in enumerate(xs):
        card(c, x, lo, x + w, hi, color=PALE, width=1.2)
        lines(c, x + w / 2, hi - 0.4, STAGES[k], pos="center", step=0.44, color=(GAS, BROWN, GAS, BROWN)[k])
    a = xs[0]
    rect(c, a + 0.2, 4.2, a + w - 0.2, 5.9, color=None, fill=tint(SOIL, 0.5))
    tree(c, a + 0.75, 5.9, 0.95)
    for u, v in ((0.85, 5.35), (2.3, 5.3), (1.55, 4.65)):
        gas(c, a + u, v, 0.35)
    c.path([(a + 1.55, 7.2), (a + 1.55, 6.2)], color=WATER, width=1.6)
    way(c, (a + 1.55, 6.9), (a + 1.55, 5.95), color=WATER, width=1.8)
    a = xs[1]
    rect(c, a + 0.2, 4.2, a + w - 0.2, 7.0, color=None, fill=tint(BROWN, 0.72))
    c.polygon([(a + 1.35, 7.0), (a + 1.2, 5.9), (a + 1.4, 5.0), (a + 1.25, 4.2), (a + 1.85, 4.2), (a + 1.95, 5.0), (a + 1.75, 5.9), (a + 1.7, 7.0)], fill=tint(WATER, 0.45), color=WATER, width=1.0)
    for y in (6.2, 5.0):
        way(c, (a + 0.5, y), (a + 1.2, y), color=BROWN, width=2.0)
        way(c, (a + 2.6, y), (a + 1.9, y), color=BROWN, width=2.0)
    a = xs[2]
    c.polygon([(a + 0.2, 4.2), (a + 0.2, 7.0), (a + 0.9, 6.7), (a + 1.35, 5.5), (a + w - 0.2, 5.2), (a + w - 0.2, 4.2)], fill=tint(BROWN, 0.72), color=None)
    c.polygon([(a + 1.2, 5.75), (a + 1.42, 5.5), (a + w - 0.2, 5.2), (a + w - 0.2, 5.45), (a + 1.5, 5.75)], fill=tint(WATER, 0.45), color=WATER, width=1.0)
    c.path([(a + 0.4, 6.2), (a + 1.3, 5.65)], color=WATER, width=2.0, layer=MARK)
    way(c, (a + 2.1, 5.7), (a + 2.1, 6.4), color=GAS, width=1.8)
    gas(c, a + 2.1, 6.82, 0.36)
    a = xs[3]
    c.polygon([(a + 0.2, 4.2), (a + 0.2, 6.6), (a + 2.0, 6.45), (a + 1.9, 6.15), (a + 1.0, 5.9), (a + 0.75, 4.55), (a + w - 0.2, 4.5), (a + w - 0.2, 4.2)], fill=tint(BROWN, 0.72), color=None)
    c.path([(a + 0.2, 6.68), (a + 2.05, 6.52), (a + 2.3, 6.2), (a + 2.35, 4.5)], color=WATER, width=2.4)
    curtain(c, a + 1.05, a + 1.95, lambda u: 5.92 + 0.28 * (u - a - 1.05), (0.7, 1.0, 0.85))
    # the index below the four pictures
    zero = 2.15
    c.segment((0.2, zero), (W - 0.2, zero), color=INK, width=1.0)
    words(c, 0.25, zero + 0.3, "full: 0", pos="right", color=GREY)
    mids = [x + w / 2 for x in xs]
    path = [(mids[0], 1.0), (mids[1] - 0.6, 1.45), (mids[1] + 0.6, 2.0), (mids[2] - 0.9, 2.12), (mids[2], 3.35), (mids[3] - 0.4, 2.75), (mids[3] + 1.1, 2.35)]
    c.path(smooth(path), color=WATER, width=2.4)
    lines(c, 0.25, 0.75, ["below zero"], color=WATER)
    words(c, mids[1] + 0.35, 1.5, "near zero", pos="right", color=WATER)
    words(c, mids[2] + 0.75, 3.55, "above zero", pos="right", color=WATER)
    words(c, W - 0.2, 0.45, "the index of calcite, drawn, not to scale", pos="left", color=GREY)

