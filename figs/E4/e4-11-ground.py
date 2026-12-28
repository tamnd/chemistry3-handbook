"""E4, Chapter 11: the hill, the gaps and the ways of the water. Invented ground, not to scale."""

from _e4_gwt import (
    BACK,
    BROWN,
    CLAY,
    FILL,
    FULL,
    GREY,
    INK,
    LEAF,
    MARK,
    ROCK,
    SOIL,
    WATER,
    W,
    bold,
    cloud,
    curtain,
    figure,
    joints,
    lines,
    np,
    page,
    rain,
    rect,
    smooth,
    tint,
    tree,
    way,
    words,
)

SAND = "#D9C08A"


@figure("e4-11-opening-spring-with-a-curtain", size=(FULL, 3.6), aspect="auto", kind="story",
        alt="A wooded hill of limestone, cut open. Rain falls on it and goes down through thin cracks. At its foot a spring comes out. The brook runs a short way, falls over a ledge, and under the ledge hangs a curtain of pale stone with green moss below it.")
def opening(c):
    """E4, Chapter 11, fig:gwt-opening."""
    page(c, FULL, 3.6)
    sky = [(0.0, 9.2), (0.0, 5.3), (1.2, 6.05), (2.8, 6.5), (4.2, 6.1), (5.6, 5.1), (6.7, 4.1), (7.3, 3.62), (8.6, 3.45), (9.2, 3.42), (9.2, 9.2)]
    hill = [(0.2, 0.7), (0.2, 5.42)] + sky[2:8] + [(8.6, 3.45), (10.0, 3.35), (10.25, 3.2), (10.1, 2.95), (9.5, 2.75), (9.15, 2.2), (9.05, 1.2), (13.3, 1.1), (13.3, 0.7)]
    c.polygon(hill, fill=tint(BROWN, 0.80), color=None, layer=BACK)
    joints(c, 0.2, 0.7, 9.0, 6.6, seed=5)
    c.polygon(sky, fill="white", color=None, layer=BACK)
    c.polygon(hill, fill=None, color=INK, width=1.4, layer=BACK)
    for path in ([(1.6, 6.1), (1.55, 5.2), (2.1, 4.4), (2.1, 3.5), (3.6, 3.4), (3.6, 2.7), (5.4, 2.7)], [(3.6, 6.2), (3.7, 5.2), (4.5, 4.4), (4.5, 3.4), (5.4, 2.7)], [(5.4, 2.7), (6.3, 3.0), (7.3, 3.55)]):
        c.path(path, color=WATER, width=2.2, layer=FILL)
    way(c, (5.4, 2.7), (6.9, 3.32), color=WATER, width=2.2)
    for x, y, s in ((0.75, 5.75, 1.0), (1.6, 6.15, 1.15), (2.5, 6.4, 1.05), (3.4, 6.3, 1.15), (4.35, 6.0, 0.95), (5.2, 5.4, 0.9), (6.0, 4.75, 0.8)):
        tree(c, x, y, s)
    cloud(c, 1.6, 8.45, 1.1)
    cloud(c, 4.2, 8.35, 1.0)
    rain(c, 0.9, 5.0, 7.4, 8.0)
    c.polygon([(7.3, 3.62), (8.6, 3.45), (10.0, 3.35), (10.25, 3.22), (10.3, 3.42), (8.6, 3.62), (7.35, 3.78)], fill=tint(WATER, 0.35), color=WATER, width=0.8, layer=MARK)
    curtain(c, 9.33, 10.2, lambda x: 2.62 + 0.42 * (x - 9.33), (0.85, 1.1, 1.35, 1.25, 1.5))
    for k, x in enumerate((10.32, 10.42, 10.52)):
        c.path([(10.27, 3.34), (x, 3.15), (x + 0.05, 2.2), (x + 0.02 * k, 1.2)], color=WATER, width=1.6, layer=MARK)
    c.polygon([(9.1, 1.18), (9.3, 1.35), (13.3, 1.3), (13.3, 1.1)], fill=tint(WATER, 0.35), color=WATER, width=0.8, layer=FILL)
    for k in range(9):
        c.circle((9.2 + 0.13 * k, 1.42 + 0.05 * (k % 3)), 0.09, color=LEAF, fill=tint(LEAF, 0.35), width=0.7, layer=MARK)
    words(c, 5.5, 8.0, "rain", pos="right", color=WATER)
    words(c, 5.0, 7.0, "a wooded hill of limestone", pos="right")
    words(c, 7.5, 4.25, "the spring", pos="right", color=WATER)
    c.segment((8.0, 4.05), (7.5, 3.75), color=GREY, width=0.8)
    words(c, 10.9, 3.5, "a ledge", pos="right")
    c.segment((10.8, 3.5), (10.35, 3.4), color=GREY, width=0.8)
    lines(c, 10.9, 2.65, ["a curtain", "of stone"], color=BROWN)
    c.segment((10.8, 2.5), (10.12, 2.4), color=GREY, width=0.8, layer=MARK)
    words(c, 10.9, 1.7, "moss", pos="right", color=LEAF)
    c.segment((10.8, 1.68), (10.25, 1.5), color=GREY, width=0.8, layer=MARK)
    words(c, 13.3, 0.35, "drawn, not to scale", pos="left", color=GREY)


@figure("e4-11-gaps-not-lakes", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A cut through the ground. Round grains of sand touch each other. In the upper part the gaps between them hold air and a little water. From the water table down all gaps are full of water. At the bottom lies clay, made of thin flat plates close together.")
def gaps(c):
    """E4, Chapter 11, fig:gwt-gaps."""
    page(c, FULL, 2.9)
    rng = np.random.default_rng(7)
    x1, table = 8.22, 4.95
    rect(c, 0.3, 1.9, x1, table, color=None, fill=tint(WATER, 0.45), layer=BACK)
    rect(c, 0.3, table, x1, 6.45, color=None, fill="#FFFFFF", layer=BACK)
    r, y, odd = 0.36, 2.22, 0
    while y < 6.3:
        x = 0.3 + r * (2 if odd else 1)
        while x < x1 - 0.8 * r:
            q = r * float(rng.uniform(0.86, 1.0))
            if y > table:
                c.circle((x, y), q + 0.045, color=WATER, fill=None, width=0.9, layer=FILL)
            c.circle((x, y), q, color=tint(INK, 0.45), fill=SAND, width=0.8, layer=FILL)
            x += 2 * r
        y, odd = y + 1.76 * r, 1 - odd
    rect(c, 0.3, 0.45, x1, 1.9, color=None, fill=tint(CLAY, 0.55), layer=FILL)
    for _ in range(170):
        u, v = float(rng.uniform(0.4, x1 - 0.5)), float(rng.uniform(0.55, 1.82))
        c.segment((u, v), (u + 0.38, v + float(rng.uniform(-0.05, 0.05))), color=tint(CLAY, 0.1), width=1.0, layer=MARK)
    rect(c, 0.3, 0.45, x1, 6.45, width=1.2, layer=MARK)
    c.segment((0.3, table), (x1 + 0.5, table), color=WATER, width=1.8, layer=MARK)
    bold(c, 8.85, table, "the water table", pos="right", color=WATER)
    lines(c, 8.85, 6.3, ["gaps with air in them,", "and wet grains"])
    lines(c, 8.85, 3.75, ["all gaps are full of water,", "and the grains still touch"])
    lines(c, 8.85, 1.4, ["clay: the gaps are too", "narrow for a flow"], color=CLAY)


@figure("e4-11-a-slow-walk", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A hill cut open, with a brook in the valley on the right. Three arrows show ways of the water. A short one runs through the soil to the slope: days or weeks. A middle one runs through the rock to the brook: years. A deep one goes down where the clay ends and runs below the clay: thousands of years.")
def walk(c):
    """E4, Chapter 11, fig:gwt-slow-walk."""
    page(c, FULL, 3.0)
    x = np.linspace(0.2, 13.26, 60)
    top = lambda u: 6.75 - 2.75 / (1 + np.exp(-(u - 7.0) / 0.95)) + 0.16 * max(0.0, u - 10.6) ** 2  # noqa: E731
    line = [(float(u), float(top(u))) for u in x]
    c.polygon([(0.2, 0.5)] + line + [(13.26, 0.5)], fill=tint(BROWN, 0.86), color=None, layer=BACK)
    c.polygon([(u, v - 0.4) for u, v in line] + line[::-1], fill=tint(SOIL, 0.5), color=None, layer=BACK)
    c.path(line, width=1.6)
    rng = np.random.default_rng(3)
    clay = [(3.2, 2.55), (6.0, 2.4), (9.0, 2.25), (13.26, 2.2), (13.26, 1.7), (9.0, 1.75), (6.0, 1.9), (3.3, 2.15)]
    c.polygon(clay, fill=tint(CLAY, 0.45), color=CLAY, width=0.8, layer=FILL)
    for _ in range(60):
        u = float(rng.uniform(3.4, 12.8))
        v = 2.42 - 0.03 * (u - 3.2) + float(rng.uniform(-0.3, 0.02))
        c.segment((u, v), (u + 0.35, v - 0.01), color=tint(CLAY, 0.1), width=0.8, layer=FILL)
    b = 10.6
    c.polygon([(b - 0.6, top(b - 0.6)), (b - 0.3, top(b) - 0.4), (b + 0.3, top(b) - 0.4), (b + 0.6, top(b + 0.6))], fill=tint(WATER, 0.35), color=WATER, width=1.0, layer=MARK)
    words(c, b, 4.45, "a brook", color=WATER)
    c.path([(5.5, float(top(5.5)) - 0.12), (6.3, float(top(6.3)) - 0.26), (7.2, float(top(7.2)) - 0.26)], color=WATER, width=2.4, layer=MARK)
    way(c, (7.2, float(top(7.2)) - 0.26), (7.85, float(top(7.85)) - 0.03), color=WATER, width=2.4)
    bend = [(3.0, 6.3), (3.4, 5.0), (4.4, 3.95), (6.0, 3.25), (8.0, 3.0), (9.5, 3.15)]
    c.path(smooth(bend), color=WATER, width=2.4, layer=MARK)
    way(c, (9.5, 3.15), (10.3, 3.45), color=WATER, width=2.4)
    deep = [(1.1, 6.2), (1.2, 4.2), (1.7, 2.3), (3.0, 1.3), (5.5, 1.05)]
    c.path(smooth(deep), color=WATER, width=2.4, layer=MARK)
    way(c, (5.5, 1.05), (12.6, 0.98), color=WATER, width=2.4)
    words(c, 8.0, 5.6, "days or weeks", pos="right")
    words(c, 5.0, 4.15, "years", pos="right")
    words(c, 7.4, 1.35, "thousands of years", pos="right")
    rect(c, 11.95, 1.8, 12.75, 2.12, color=None, fill=tint(CLAY, 0.45), layer=MARK)
    words(c, 12.35, 1.95, "clay", color=INK)
    words(c, W - 0.2, 7.2, "drawn, not to scale", pos="left", color=GREY)


@figure("e4-11-check-where-does-it-come-from", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A cut through a valley with a scale of depth from 0 to 60 metres. A layer of clay begins at 25 metres. Well A ends at 8 metres and well C at 22 metres, both above the clay. Well B ends at 60 metres, below the clay.")
def three_wells(c):
    """E4, Chapter 11, fig:gwt-check-where."""
    page(c, FULL, 3.0)
    top, scale = 6.1, 5.2 / 62
    y = lambda m: top - scale * m  # noqa: E731
    rect(c, 1.3, y(62), 13.2, top, color=None, fill=tint(SAND, 0.35), layer=BACK)
    rect(c, 1.3, y(62), 13.2, y(5), color=None, fill=tint(WATER, 0.72), layer=BACK)
    rng = np.random.default_rng(9)
    for u, v in rng.uniform((1.4, y(61)), (13.1, top - 0.1), (420, 2)):
        if not y(32) < v < y(25):
            c.circle((float(u), float(v)), 0.035, color=None, fill="#A98F55", layer=BACK)
    rect(c, 1.3, y(32), 13.2, y(25), color=None, fill=tint(CLAY, 0.45), layer=BACK)
    c.segment((1.3, top), (13.2, top), width=1.8)
    c.segment((1.3, y(5)), (13.2, y(5)), color=WATER, width=1.2, dash="dashed")
    c.segment((1.3, y(62)), (1.3, top), width=0.8)
    for m in (0, 10, 20, 30, 40, 50, 60):
        c.segment((1.2, y(m)), (1.3, y(m)), width=0.7)
        words(c, 1.1, y(m), str(m), pos="left", size="footnotesize", tick=True)
    words(c, 0.2, 6.75, "depth, m", pos="right")
    for name, x, m in (("A", 4.0, 8), ("B", 7.0, 60), ("C", 10.0, 22)):
        rect(c, x - 0.16, y(m), x + 0.16, top + 0.25, color=INK, fill="white", width=1.4)
        if m > 5:
            rect(c, x - 0.13, y(m) + 0.03, x + 0.13, y(5), color=None, fill=tint(WATER, 0.3))
        bold(c, x, 6.85, f"well {name}: {m} m")
    words(c, 12.9, (y(25) + y(32)) / 2, "clay", pos="left", color="white")
    words(c, 13.05, y(2.5), "the water table is at 5 m", pos="left", color=WATER)
    words(c, 12.9, y(14), "sand", pos="left")
    words(c, 12.9, y(45), "sand", pos="left")
