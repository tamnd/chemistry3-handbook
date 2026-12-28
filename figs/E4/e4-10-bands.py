"""E4, Chapter 10: iron in bands. The sea after Dreher 2021, the times after the encyclopedia. Nothing here is to scale."""

from _e4_rbd import (
    BACK,
    BLACK,
    BROWN,
    FILL,
    FULL,
    GREEN,
    GREY,
    INK,
    LEAF,
    MELT,
    OXYGEN,
    RED,
    SULFUR,
    WATER,
    W,
    ball,
    bold,
    card,
    figure,
    ion,
    lines,
    np,
    page,
    rect,
    tint,
    waves,
    way,
    words,
)

SKIN = "#E8C9A9"


@figure("e4-10-bands", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A piece of banded iron formation: dark layers of magnetite and hematite between red layers of fine quartz, some as thick as a finger, some as thin as a hair. A hand lies on it for the size.")
def bands(c):
    """E4, Chapter 10, fig:rbd-bands."""
    page(c, FULL, 2.8)
    rng = np.random.default_rng(12)
    x = np.linspace(0.3, 9.6, 60)
    bend = 0.16 * np.sin(x / 1.9) + 0.07 * np.sin(x / 0.7 + 1)
    y, k, edges = 0.5, 0, []
    while y < 6.3:
        edges.append((y, k % 2))
        y += float(rng.choice([0.07, 0.12, 0.2, 0.34, 0.5], p=[0.3, 0.2, 0.2, 0.2, 0.1]))
        k += 1
    edges.append((6.45, 0))
    for (a, dark), (b, _) in zip(edges, edges[1:]):
        lo = [(float(u), a + float(v) * a / 6) for u, v in zip(x, bend)]
        hi = [(float(u), b + float(v) * b / 6) for u, v in zip(x, bend)]
        c.polygon(lo + hi[::-1], fill=tint(BLACK, 0.1) if dark else tint(RED, 0.3), color=None, layer=BACK)
    hand = [(6.0, 0.1), (5.95, 1.0), (5.55, 1.6), (4.75, 2.35), (4.85, 2.65), (5.15, 2.65), (5.85, 2.2), (5.9, 3.7), (6.03, 3.95), (6.2, 3.95), (6.32, 3.7), (6.38, 2.75),
            (6.45, 4.15), (6.58, 4.4), (6.76, 4.4), (6.88, 4.15), (6.9, 2.75), (7.02, 3.95), (7.14, 4.17), (7.31, 4.17), (7.43, 3.95), (7.4, 2.65), (7.6, 3.4), (7.71, 3.58),
            (7.86, 3.55), (7.95, 3.35), (7.85, 1.9), (7.6, 1.0), (7.6, 0.1)]
    c.polygon(hand, fill=SKIN, color=INK, width=1.2, layer=FILL)
    lines(c, 10.0, 5.6, ["dark: iron oxides,", "magnetite, hematite"], color=BLACK)
    lines(c, 10.0, 4.1, ["red: fine quartz", "with a little hematite"], color=RED)
    lines(c, 10.0, 2.6, ["as thick as a finger,", "or as a hair"], color=GREY)


@figure("e4-10-ore-in-time", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="A line of time from 4000 million years ago to today. Banded iron: the oldest at 3700, most of it between 2800 and 2500, one more peak at 1850, and a small one together with ice at 750. After that nothing until today.")
def ore_in_time(c):
    """E4, Chapter 10, fig:rbd-ore-in-time."""
    page(c, FULL, 2.1)
    at = lambda t: 13.0 - 12.4 * t / 4000  # noqa: E731
    c.segment((at(4000), 1.5), (at(0), 1.5), width=1.2)
    for t in range(0, 4001, 500):
        c.segment((at(t), 1.5), (at(t), 1.36), width=0.8)
        words(c, at(t), 1.05, f"{t}" if t else "today", size="footnotesize", tick=True)
    words(c, W / 2, 0.4, "millions of years ago")
    rect(c, at(2800), 1.5, at(2500), 3.9, fill=tint(RED, 0.2))
    for t, h in ((3700, 0.45), (1850, 1.6), (750, 0.45)):
        c.polygon([(at(t + 70), 1.5), (at(t), 1.5 + h), (at(t - 70), 1.5)], fill=tint(RED, 0.2), color=INK, width=1.0, layer=FILL)
    words(c, at(3700), 2.35, "the oldest")
    words(c, at(2650), 4.3, "most of it")
    words(c, at(1850), 3.5, "one more peak")
    words(c, at(750), 2.35, "a small one, with ice")
    words(c, at(0), 4.75, "heights drawn, not measured", pos="left", color=GREY)


@figure("e4-10-iron-travels", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="A cut through an old sea. On the right, hot springs on the deep floor give iron ions with charge two plus. The water carries them to the left, up onto a shallow shelf. There light from the sun comes in, the iron loses an electron, and red and dark bands grow on the floor of the shelf.")
def iron_travels(c):
    """E4, Chapter 10, fig:rbd-iron-travels."""
    page(c, FULL, 3.1)
    top = 6.0
    floor = [(0.2, 4.2), (4.6, 4.1), (5.6, 3.6), (7.4, 1.9), (8.4, 1.35), (10.2, 1.3), (10.6, 1.75), (10.85, 1.75), (11.2, 1.3), (13.3, 1.25)]
    c.polygon([(0.2, top)] + floor + [(13.3, top)], fill=tint(WATER, 0.82), color=None, layer=BACK)
    c.polygon([(0.2, 0.75)] + floor + [(13.3, 0.75)], fill=tint(GREY, 0.55), color=None, layer=BACK)
    c.path(floor, width=1.4)
    waves(c, 0.2, 13.3, top)
    for j in range(4):
        y = 4.2 - 0.14 * j
        c.polygon([(0.2, y), (4.4, y - 0.09), (4.4, y - 0.23), (0.2, y - 0.14)], fill=tint(BLACK if j % 2 else RED, 0.2), color=None, layer=FILL)
    for x in (0.9, 2.0, 3.1):
        way(c, (x, 7.5), (x + 0.35, 6.25), color=MELT)
    words(c, 3.7, 7.2, "light", pos="right", color=MELT)
    c.polygon([(10.6, 1.75), (10.45, 2.6), (10.9, 3.2), (11.1, 2.5), (10.85, 1.75)], fill=tint(BLACK, 0.45), color=None, layer=FILL)
    words(c, 11.35, 2.0, "hot springs", pos="right", color=BLACK)
    for x, y in ((10.2, 3.5), (9.0, 3.9), (7.8, 4.4), (6.6, 4.8), (5.3, 5.05)):
        ball(c, x, y, 0.17, GREEN, k=0.3)
    way(c, (9.8, 4.35), (5.0, 5.65), color=GREEN)
    words(c, 9.7, 5.25, ion(2) + " travels in the water", color=GREEN)
    way(c, (1.7, 5.4), (1.7, 4.3), color=RED)
    words(c, 1.95, 5.1, ion(3) + " falls", pos="right", color=RED)
    words(c, 2.3, 3.2, "bands on the shelf")
    words(c, 9.0, 0.4, "deep sea without oxygen")
    words(c, 13.3, 7.2, "not to scale", pos="left", color=GREY)


@figure("e4-10-light-or-little-oxygen", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Three ways side by side. In each an iron ion with charge two plus gives one electron. First way: to oxygen from small living things. Second way: to carbon dioxide, inside a bacterium in the light. Third way: to hydrogen ions, by hard ultraviolet light. All three end in the same brown mud, Fe(OH)3.")
def light_or_oxygen(c):
    """E4, Chapter 10, fig:rbd-light-or-oxygen."""
    page(c, FULL, 2.9)
    rows = (("oxygen", OXYGEN, "O$_2$ takes it", "O$_2$", "made by life", "in the light"),
            ("life without oxygen", LEAF, "carbon takes it", "CO$_2$", "in a bacterium", "in weak light"),
            ("light without life", MELT, "hydrogen takes it", "H$^+$", "hard ultraviolet light", "lifts the electron"))
    for k, (name, color, who, sign, a, b) in enumerate(rows):
        x = 2.3 + 4.43 * k
        card(c, x - 2.1, 2.05, x + 2.1, 7.1, color=color, fill=tint(color, 0.93), width=1.2)
        bold(c, x, 6.65, name, color=color)
        ball(c, x - 1.25, 5.2, 0.5, GREEN, ion(2), k=0.7)
        ball(c, x + 1.25, 5.2, 0.5, color, sign, k=0.7)
        way(c, (x - 0.65, 5.2), (x + 0.65, 5.2), color=INK)
        words(c, x, 5.55, "e$^-$")
        words(c, x, 4.15, who)
        words(c, x, 3.2, a, color=GREY)
        words(c, x, 2.65, b, color=GREY)
        way(c, (x, 1.95), (x, 1.2), color=BROWN)
    rect(c, 0.2, 0.3, 13.26, 1.1, color=BROWN, fill=tint(BROWN, 0.75))
    words(c, W / 2, 0.7, "the same brown mud, Fe(OH)$_3$")


@figure("e4-10-check-why-not-today", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three seas with a hot spring at the bottom. In the deep water of sea 1 there is oxygen. In that of sea 2 there is no oxygen, but sulfide. In that of sea 3 there is neither oxygen nor sulfide.")
def why_not_today(c):
    """E4, Chapter 10, fig:rbd-check-why-not-today."""
    page(c, FULL, 2.6)
    for k, (name, a, color) in enumerate((("sea 1", ["O$_2$"], OXYGEN), ("sea 2", ["no O$_2$", "HS$^-$"], SULFUR), ("sea 3", ["no O$_2$", "no HS$^-$"], GREY))):
        x = 0.15 + 4.47 * k
        bold(c, x + 2.1, 6.15, name)
        rect(c, x, 0.9, x + 4.2, 5.4, color=None, fill=tint(WATER, 0.82))
        waves(c, x, x + 4.2, 5.4)
        c.polygon([(x, 0.5), (x, 3.9), (x + 1.0, 3.7), (x + 1.9, 1.3), (x + 2.9, 1.1), (x + 3.1, 1.5), (x + 3.35, 1.5), (x + 3.55, 1.1), (x + 4.2, 1.05), (x + 4.2, 0.5)],
                  fill=tint(GREY, 0.5), color=INK, width=1.0, layer=FILL)
        way(c, (x + 3.22, 1.6), (x + 3.22, 2.45), color=GREEN)
        words(c, x + 3.22, 2.8, ion(2), color=GREEN)
        for j, t in enumerate(a):
            words(c, x + 2.35, 4.6 - 0.6 * j, t, pos="right", color=color if color != GREY else INK)
        words(c, x + 0.5, 4.2, "shelf")
