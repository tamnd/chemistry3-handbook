"""E4, Chapter 10: two problems and the summary. The core from a lake is invented."""

from _e4_rbd import (
    BLACK,
    BROWN,
    FILL,
    FULL,
    GREEN,
    GREY,
    INK,
    MARK,
    OXYGEN,
    PALE,
    RED,
    WATER,
    Plot,
    blob,
    bold,
    card,
    figure,
    ion,
    leaf,
    np,
    page,
    price,
    rect,
    tint,
    waves,
    words,
)


@figure("e4-10-problem-buried-leaves", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A column on one square metre of ground. Above it the air with 2300 kilograms of oxygen. Below it black shale with one percent carbon and a density of 2400 kilograms per cubic metre; its thickness carries a question mark.")
def buried(c):
    """E4, Chapter 10, fig:rbd-buried-leaves."""
    page(c, FULL, 2.8)
    assert round(3.7e19 * 0.032 / 5.1e14, -2) == 2300
    a, b, d, e = 4.2, 6.7, 0.8, 0.45
    side = lambda y0, y1, color, k: (c.polygon([(b, y0), (b + d, y0 + e), (b + d, y1 + e), (b, y1)], fill=tint(color, k - 0.12), color=INK, width=1.0, layer=FILL),  # noqa: E731
                                     rect(c, a, y0, b, y1, fill=tint(color, k), width=1.0))
    side(0.35, 3.0, BLACK, 0.4)
    side(3.0, 6.2, OXYGEN, 0.88)
    c.polygon([(a, 6.2), (b, 6.2), (b + d, 6.65), (a + d, 6.65)], fill=tint(OXYGEN, 0.95), color=INK, width=1.0, layer=FILL)
    for x, y, t in ((4.8, 2.4, 0.4), (6.0, 1.9, 2.4), (4.9, 1.1, 1.2), (6.0, 0.8, 0.1)):
        leaf(c, x, y, 0.32, t, color=BLACK, k=0.2)
    c.segment((3.7, 0.35), (3.7, 3.0), width=1.0)
    for y in (0.35, 3.0):
        c.segment((3.55, y), (3.85, y), width=1.0)
    words(c, 3.4, 1.68, r"\textbf{?}", pos="left")
    bold(c, 7.9, 5.3, "air", pos="right", color=OXYGEN)
    words(c, 7.9, 4.7, "2300 kg of O$_2$", pos="right")
    bold(c, 7.9, 2.3, "black shale", pos="right")
    words(c, 7.9, 1.7, "1 percent carbon", pos="right")
    words(c, 7.9, 1.15, "2400 kg/m$^3$", pos="right")
    words(c, 3.4, 5.0, "on one", pos="left")
    words(c, 3.4, 4.5, "square metre", pos="left")


@figure("e4-10-problem-a-core-from-a-lake", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A core from the bottom of a lake with water above it. From top to bottom: 2 cm of brown mud, little organic matter; 18 cm of black mud, much organic matter and sulfide; 25 cm of grey mud, little organic matter and no sulfide; 15 cm of red sand, no organic matter.")
def core(c):
    """E4, Chapter 10, fig:rbd-core-from-a-lake."""
    page(c, FULL, 2.9)
    x0, x1, k, top = 1.7, 3.9, 0.095, 6.3
    rect(c, x0, top, x1, 7.0, color=None, fill=tint(WATER, 0.75))
    waves(c, x0, x1, 7.0)
    words(c, 4.3, 6.85, "lake water", pos="right", color=WATER)
    depth, rng = 0, np.random.default_rng(3)
    layers = ((2, BROWN, "brown mud", "little organic matter", 6.15), (18, BLACK, "black mud", "much organic matter, and sulfide", 5.1), (25, GREY, "grey mud", "little organic matter, no sulfide", 3.1), (15, RED, "red sand", "no organic matter", 1.2))
    for thick, color, name, found, y in layers:
        a, b = top - k * depth, top - k * (depth + thick)
        rect(c, x0, b, x1, a, color=None, fill=tint(color, 0.2 if color != GREY else 0.45))
        if name == "red sand":
            for u, v in rng.uniform((x0 + 0.15, b + 0.15), (x1 - 0.15, a - 0.15), (45, 2)):
                c.circle((float(u), float(v)), 0.06, color=None, fill=tint(RED, 0.65), layer=MARK)
        words(c, x0 - 0.2, a + {0: 0.12, 2: -0.08}.get(depth, 0), f"{depth}", size="footnotesize", pos="left", tick=True)
        c.segment((x0 - 0.12, a), (x0, a), width=0.8)
        c.segment((x1 + 0.08, (a + b) / 2), (4.2, y), color=GREY, width=0.8)
        bold(c, 4.3, y, name, pos="right", color=color)
        words(c, 6.6, y, found, pos="right")
        depth += thick
    words(c, x0 - 0.2, top - k * depth, "60 cm", size="footnotesize", pos="left", tick=True)
    c.polygon([(x0, top - k * depth), (x1, top - k * depth), (x1, top), (x0, top)], color=INK, width=1.4, layer=MARK)
    words(c, 13.3, 0.35, "invented", pos="left", color=GREY)


@figure("e4-10-summary-colour-is-a-measurement", size=(FULL, 3.5), aspect="auto", kind="story",
        alt="Four cards. A place on the map: iron dissolved below a falling border, solid above it. A price held by a pair: the line of a buffer that rises with the temperature. A colour that weighs oxygen: a grain with a red skin, one tenth of the red oxide is new oxygen. A date that is a range: a bar from 2500 to 2420 for the first oxygen and one from 2330 to 2220 for the lasting one.")
def summary(c):
    """E4, Chapter 10, fig:rbd-summary."""
    page(c, FULL, 3.5)
    names = ("a place on the map", "a price held by a pair", "a colour that weighs oxygen", "a date that is a range")
    for k, name in enumerate(names):
        x, y = 0.1 + 6.7 * (k % 2), 4.6 - 4.4 * (k // 2)
        card(c, x, y, x + 6.5, y + 4.1, color=PALE, fill="white", width=1.0)
        bold(c, x + 3.25, y + 3.65, name)
    c.polygon([(1.0, 7.7), (2.3, 7.7), (5.6, 5.4), (5.6, 5.3), (1.0, 5.3)], fill=tint(WATER, 0.8), color=None, layer=FILL)
    c.polygon([(2.3, 7.7), (5.6, 5.4), (5.6, 7.7)], fill=tint(RED, 0.75), color=None, layer=FILL)
    c.segment((2.3, 7.7), (5.6, 5.4), color=RED, width=2.0)
    c.path([(1.0, 7.8), (1.0, 5.3), (5.7, 5.3)], width=1.0)
    words(c, 2.3, 6.1, ion(2) + " travels", color=GREEN)
    words(c, 4.7, 7.15, ion(3) + " falls", color=RED)
    words(c, 5.7, 4.95, "pH", pos="left")
    words(c, 0.75, 7.6, "$E$", pos="center")
    p = Plot(c, (7.7, 5.3, 12.7, 7.7), (700, 1200), (-18, -7))
    c.path([(7.7, 7.8), (7.7, 5.3), (12.8, 5.3)], width=1.0)
    t = np.linspace(700, 1200, 60)
    p.points(t, [price("QFM", u) for u in t], color=BLACK, width=2.2)
    words(c, 12.7, 4.95, "temperature", pos="left")
    words(c, 7.95, 7.35, "log $f$", pos="right")
    words(c, 12.6, 5.85, "one line, one pair", pos="left")
    c.polygon(blob(1.7, 1.75, 0.95, 8), fill="#EEF2F6", color=RED, width=4.0, layer=FILL)
    words(c, 1.7, 1.75, "quartz")
    words(c, 3.0, 2.6, "100 g of red oxide:", pos="right")
    rect(c, 3.0, 1.75, 6.3, 2.15, fill=tint(RED, 0.3))
    rect(c, 3.0, 1.75, 3.33, 2.15, fill=tint(OXYGEN, 0.1))
    words(c, 3.0, 1.3, "10 g of new oxygen", pos="right", color=OXYGEN)
    at = lambda v: 7.3 + 5.5 * (2600 - v) / 500  # noqa: E731
    c.segment((7.1, 1.05), (13.0, 1.05), width=1.0)
    for v in (2600, 2400, 2200):
        c.segment((at(v), 1.05), (at(v), 0.95), width=0.8)
        words(c, at(v), 0.62, str(v), size="footnotesize", tick=True)
    for a, b, color, t in ((2500, 2420, tint(RED, 0.5), "first"), (2330, 2220, RED, "lasting")):
        rect(c, at(a), 1.05, at(b), 1.95, fill=color)
        words(c, (at(a) + at(b)) / 2, 2.35, t)
    words(c, 10.05, 2.95, "oxygen in the air, millions of years ago", color=GREY, size="footnotesize")
