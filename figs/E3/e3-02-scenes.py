"""E3, Chapter 2: the scenes. Three slices, the three views, where to keep what, the press test and the way of the chain."""

from _e3_02 import BACK, DOWN, FULL, GREY, INK, SUGAR, WATER, Plot, card, drop, figure, head, hexagon, math, np, page, rect, tint, words
from _e3_02_model import opened

CRUST, CRUMB, COLD = "#92400E", "#FDF0DC", "#0369A1"


def slice_of_bread(c, x, y, w=1.7, h=1.7, pores=True, seed=1, press=0.0):
    """A slice from the front, with its lower left corner at (x, y). press is the depth of a hollow in the top."""
    n = 30
    top = []
    for k in range(n + 1):
        u = k / n
        v = h * (0.8 + 0.2 * math.sin(math.pi * u) ** 0.5) - press * math.exp(-(((u - 0.5) / 0.13) ** 2))
        top.append((x + w * (0.02 + 0.96 * u), y + v))
    c.polygon([(x + 0.06, y), (x + w - 0.06, y), *reversed(top)], color=CRUST, fill=CRUMB, width=2.4)
    if pores:
        g = np.random.default_rng(seed)
        for _ in range(int(14 * w * h / 2.9)):
            c.circle((x + w * g.uniform(0.14, 0.86), y + h * g.uniform(0.12, 0.62)), g.uniform(0.03, 0.08), color="#D6A25E", fill="white", width=0.6)


def bag(c, x0, y0, x1, y1):
    """A closed clear bag with its slide at the top."""
    c.rounded_rect(x0, y0, x1, y1, 0.1, color=GREY, width=0.9)
    c.segment((x0, y1 - 0.16), (x1, y1 - 0.16), color=COLD, width=2.0)


def finger(c, x, y):
    """A finger that points down with its tip at (x, y)."""
    skin = "#E7B48F"
    pts = [(x + 0.2 * math.cos(math.radians(a)), y + 0.2 + 0.2 * math.sin(math.radians(a))) for a in range(180, 361, 15)]
    c.polygon([(x - 0.2, y + 1.0), *pts, (x + 0.2, y + 1.0)], color="#9A6340", fill=skin, width=1.1)
    c.path([(x - 0.1, y + 0.14), (x - 0.09, y + 0.3), (x + 0.09, y + 0.3), (x + 0.1, y + 0.14)], color="#9A6340", width=0.7)


@figure("e3-02-opening-three-slices", size=(FULL, 2.75), kind="drawing",
        alt="Three slices of bread in closed bags in three places: a cupboard, a fridge and a freezer. A finger presses each slice from above. In the cupboard the finger goes deep into the slice. In the fridge it makes nearly no hollow. "
            "Over the freezer stands a question mark.")
def opening(c):
    page(c, FULL, 2.75)
    for j, (name, t, press, ink) in enumerate((("cupboard", "20 °C", 0.42, "#A16207"), ("fridge", "4 °C", 0.05, COLD), ("freezer", "$-$18 °C", 0.0, "#4338CA"))):
        x = 0.1 + 4.5 * j
        c.rounded_rect(x, 0.15, x + 4.25, 5.95, 0.14, color=ink, width=1.4, fill=tint(ink, 0.92), layer=BACK)
        head(c, x + 2.12, 6.4, name, ink)
        words(c, x + 3.5, 5.5, t, color=ink)
        rect(c, x + 0.3, 0.95, x + 3.95, 1.1, tint(ink, 0.5))
        slice_of_bread(c, x + 1.05, 1.25, 2.1, 2.15, True, j + 1, press)
        bag(c, x + 0.75, 1.14, x + 3.45, 3.95) if j == 2 else bag(c, x + 0.75, 1.14, x + 3.45, 3.62 if j == 0 else 3.75)
        if j < 2:
            finger(c, x + 2.1, 3.0 if j == 0 else 3.36)
        else:
            c.text((x + 2.1, 4.8), r"\Huge ?", color=ink)
        words(c, x + 2.12, 0.55, ("soft after two days", "firm after two days", "after two days?")[j])


@figure("e3-02-three-views-starch", size=(FULL, 2.6), kind="three-views",
        alt="Three fields. Left, what you see: a spoon in a pot of thick paste. Middle, what the particles do: a wide pale grain with loose chains round it and drops of water inside. "
            "Right, what you write: a curve of the swollen grains in percent against the temperature, with a steep rise near 62 degrees.")
def views(c):
    page(c, FULL, 2.6)
    for x, t in ((0.1, "what you see"), (4.6, "what the particles do"), (9.1, "what you write")):
        card(c, x, 0.1, x + 4.25, 5.75, "muted")
        words(c, x + 2.12, 6.15, t)
    pot = "#64748B"
    c.polygon([(0.75, 1.0), (3.7, 1.0), (3.7, 3.5), (0.75, 3.5)], color=pot, fill=tint(pot, 0.85), width=1.6)
    c.polygon([(0.85, 1.1), (3.6, 1.1), (3.6, 2.9), (2.9, 3.05), (2.2, 2.85), (1.5, 3.0), (0.85, 2.85)], color=None, fill=tint(SUGAR, 0.8))
    for s in (-1, 1):
        c.segment((2.22 + 1.48 * s, 3.1), (2.22 + 1.85 * s, 3.1), color=pot, width=3.0)
    c.segment((2.1, 2.4), (3.1, 5.1), color=INK, width=2.6)
    words(c, 2.2, 0.55, "a paste, thick when hot", size="footnotesize")
    c.circle((6.72, 3.2), 1.35, color=SUGAR, fill=tint(SUGAR, 0.9), width=1.4)
    g = np.random.default_rng(3)
    for m in range(9):
        f = 2 * math.pi * (m + 0.3) / 9
        px, py, h = 6.72 + 1.62 * math.cos(f), 3.2 + 1.62 * math.sin(f), g.uniform(0, math.pi)
        c.path([(px + 0.3 * s * math.cos(h) - 0.07 * math.sin(7 * s) * math.sin(h), py + 0.3 * s * math.sin(h) + 0.07 * math.sin(7 * s) * math.cos(h)) for s in np.linspace(-1, 1, 17)], color=DOWN, width=1.3)
    for u, v in ((-0.7, 0.5), (0.1, 0.85), (0.75, 0.3), (-0.25, -0.1), (0.45, -0.6), (-0.6, -0.7), (0.05, 0.3)):
        drop(c, 6.72 + u, 3.15 + v, 0.11)
    words(c, 6.72, 0.55, "water in, chains out", size="footnotesize")
    p = Plot(c, (10.35, 1.45, 13.05, 4.75), (45, 80), (0, 105))
    p.axes((50, 60, 70, 80), (0, 50, 100), "", r"swollen (\%)")
    t = np.linspace(45, 80, 200)
    p.points(t, 100 * opened(t), SUGAR, 2.4)
    words(c, 11.6, 0.55, "temperature (°C)", size="footnotesize")


@figure("e3-02-check-where-to-keep", size=(FULL, 2.2), kind="drawing",
        alt="Four places in a row with a letter: A a bread box at 20 degrees, B a fridge at 4 degrees, C a freezer at minus 18 degrees, D a sunny window at 35 degrees. Under them a loaf of bread and a pot of cooked beans.")
def where(c):
    page(c, FULL, 2.2)
    for j, (letter, name, t, ink) in enumerate((("A", "bread box", "20 °C", "#A16207"), ("B", "fridge", "4 °C", COLD), ("C", "freezer", "$-$18 °C", "#4338CA"), ("D", "sunny window", "35 °C", "#B91C1C"))):
        x = 0.1 + 3.36 * j
        c.rounded_rect(x, 2.35, x + 3.15, 5.4, 0.14, color=ink, width=1.3, fill=tint(ink, 0.92), layer=BACK)
        c.circle((x + 0.42, 4.95), 0.25, color=ink, fill="white", width=1.0)
        c.text((x + 0.42, 4.95), letter, color=ink)
        words(c, x + 1.58, 3.95, name, color=ink)
        words(c, x + 1.58, 3.2, t)
    slice_of_bread(c, 2.7, 0.35, 1.5, 1.4, True, 2)
    words(c, 4.45, 1.0, "a loaf of bread", "right")
    pot = "#64748B"
    c.polygon([(8.2, 0.4), (9.9, 0.4), (9.9, 1.4), (8.2, 1.4)], color=pot, fill=tint(pot, 0.8), width=1.4)
    for k in range(6):
        c.circle((8.45 + 0.24 * k, 1.45), 0.13, color="#7F1D1D", fill=tint("#7F1D1D", 0.45), width=0.8)
    words(c, 10.15, 1.0, "cooked beans", "right")


@figure("e3-02-lab-press-test", size=(FULL, 2.6), kind="apparatus",
        alt="Side view of the test. Left, a slice of bread lies flat in a closed bag on a table and a ruler stands beside it: the height before. Right, a flat box of 200 grams lies on the closed bag and the slice is thinner: the height after ten seconds.")
def press_test(c):
    page(c, FULL, 2.6)
    c.segment((0.2, 1.2), (13.2, 1.2), color=INK, width=1.4)
    for x, h, said in ((1.0, 1.35, "before"), (7.6, 0.85, "after ten seconds")):
        c.rounded_rect(x + 0.35, 1.27, x + 4.0, 1.27 + h, 0.12, color=CRUST, fill=CRUMB, width=2.0)
        g = np.random.default_rng(5)
        for _ in range(16):
            u, v = g.uniform(0.6, 3.75), g.uniform(0.2, 0.8)
            c.circle((x + u, 1.27 + v * h), 0.07, color="#D6A25E", fill="white", width=0.6)
        c.rounded_rect(x + 0.1, 1.22, x + 4.35, 1.36 + h, 0.1, color=GREY, width=0.9)
        c.segment((x + 4.2, 1.22), (x + 4.2, 1.36 + h), color=COLD, width=2.0)
        rx = x - 0.45
        rect(c, rx, 1.22, rx + 0.4, 4.2, "#FEF3C7", GREY, 0.8)
        for k in range(28):
            c.segment((rx + (0.18 if k % 5 else 0.05), 1.22 + 0.105 * k), (rx + 0.4, 1.22 + 0.105 * k), color=GREY, width=0.5)
        c.segment((rx + 0.4, 1.27 + h), (x + 0.35, 1.27 + h), color="#B91C1C", width=1.0, dash="dashed")
        words(c, x + 2.2, 0.75, said)
    y = 1.36 + 0.85
    rect(c, 8.2, y, 11.4, y + 1.2, tint("#0F766E", 0.75), "#0F766E", 1.2)
    words(c, 9.8, y + 0.6, "flat box, 200 g")
    words(c, 1.05 + 2.15, 3.45, "slice in its closed bag")
    c.arrow((3.2, 3.15), (3.2, 2.35), color=GREY, width=1.0)
    c.rounded_rect(9.1, 4.75, 13.2, 6.3, 0.1, color="#B91C1C", fill="white", width=1.2)
    words(c, 11.15, 5.85, "LAB", color="#B91C1C")
    words(c, 11.15, 5.2, "do not eat, do not drink", color="#B91C1C", size="footnotesize")


@figure("e3-02-summary-chains-of-glucose", size=(FULL, 2.9), kind="story",
        alt="Four fields with arrows from left to right. One: rings of glucose, joined by links that point down. Two: chains lie in order in a grain. Three: hot water loosens the chains and the grain swells. "
            "Four: in the cool the chains find each other again and the bread is firm. An arrow goes back from field four to field three with the word warm.")
def summary(c):
    page(c, FULL, 2.9)
    names = (("units", "glucose, joined"), ("raw grain", "chains in order"), ("paste, fresh crumb", "chains loose: soft"), ("stale crumb", "order back: firm"))
    for j, (a, b) in enumerate(names):
        x = 0.05 + 3.4 * j
        card(c, x, 1.55, x + 3.05, 5.2, "light")
        words(c, x + 1.52, 1.1, a, color=SUGAR)
        words(c, x + 1.52, 0.5, b, color=GREY, size="footnotesize")
        if j < 3:
            c.arrow((x + 3.08, 3.4), (x + 3.38, 3.4), color=INK, width=1.6)
    pts = [(0.45 + 0.44 * k, 3.4 + 0.5 * math.sin(0.9 * k)) for k in range(6)]
    c.path(pts, color=DOWN, width=1.6)
    for q in pts:
        hexagon(c, *q, 0.2)
    for k in range(8):
        c.path([(3.75 + 0.05 * i, 1.95 + 0.41 * k + 0.09 * math.sin(0.9 * i)) for i in range(47)], color=DOWN, width=1.5)
        c.path([(3.75 + 0.05 * i, 1.95 + 0.41 * k - 0.09 * math.sin(0.9 * i)) for i in range(47)], color="#7C3A06", width=1.5)
    for k, (u, v, h) in enumerate(((7.6, 4.6, 0.3), (9.0, 4.3, -0.7), (7.7, 3.5, 1.1), (8.8, 3.2, 0.2), (8.0, 2.3, -0.3), (9.25, 2.3, 1.2))):
        c.path([(u + 0.55 * s * math.cos(h) - 0.13 * math.sin(6 * s + k) * math.sin(h), v + 0.55 * s * math.sin(h) + 0.13 * math.sin(6 * s + k) * math.cos(h)) for s in np.linspace(-1, 1, 25)], color=DOWN if k % 2 else "#7C3A06", width=1.5)
    for u, v in ((8.3, 4.85), (8.35, 3.9), (7.2, 2.9), (8.7, 2.65), (9.5, 3.5), (7.3, 1.9)):
        drop(c, u, v, 0.1)
    for u, v in ((10.55, 4.3), (11.95, 2.35)):
        for k in range(3):
            for s, ink in ((1, DOWN), (-1, "#7C3A06")):
                c.path([(u + 0.04 * i, v + 0.29 * k + s * 0.08 * math.sin(0.9 * i)) for i in range(29)], color=ink, width=1.4)
    for k, (u, v, h) in enumerate(((12.6, 4.2, -0.8), (11.0, 3.2, 0.4), (12.4, 3.5, 0.2), (11.0, 2.2, -0.4))):
        c.path([(u + 0.45 * s * math.cos(h) - 0.1 * math.sin(6 * s + k) * math.sin(h), v + 0.45 * s * math.sin(h) + 0.1 * math.sin(6 * s + k) * math.cos(h)) for s in np.linspace(-1, 1, 25)], color=DOWN if k % 2 else "#7C3A06", width=1.5)
    c.path([(11.8, 5.25), (11.8, 5.95), (8.4, 5.95), (8.4, 5.5)], color="#B91C1C", width=1.4)
    c.arrow((8.4, 5.7), (8.4, 5.25), color="#B91C1C", width=1.4)
    words(c, 10.1, 6.3, "warm to about 60 °C", color="#B91C1C")
    words(c, 6.7, 5.9, "hot water", color=WATER)

