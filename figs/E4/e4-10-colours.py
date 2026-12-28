"""E4, Chapter 10: the colours of iron, and where the oxygen went. Masses of oxygen after Holland 2006 and Uveges 2023."""

from _e4_rbd import (
    BACK,
    BAD,
    BLACK,
    BROWN,
    FILL,
    FULL,
    GREEN,
    GREY,
    INK,
    MARK,
    METAL,
    OXYGEN,
    PALE,
    RED,
    SULFUR,
    WATER,
    W,
    ball,
    blob,
    bold,
    card,
    cross,
    figure,
    ion,
    leaf,
    lines,
    np,
    page,
    rect,
    stone,
    ten,
    tint,
    waves,
    way,
    words,
)

QUARTZ = "#EEF2F6"


def grain(c, x, y, r, seed=3, skin=RED, width=3.4):
    """A grain of quartz cut open, with a thin skin."""
    pts = blob(x, y, r, seed)
    c.polygon(pts, fill=QUARTZ, color=skin, width=width, layer=FILL)


@figure("e4-10-opening-red-wall", size=(FULL, 3.5), aspect="auto", kind="story",
        alt="Left: a high wall of layers. Its upper part is red sandstone, below it lies one grey layer, and at the foot stands a small person. Right: one grain of the red sandstone, cut open. The grain is clear quartz, and only a thin red skin lies around it.")
def opening(c):
    """E4, Chapter 10, fig:rbd-opening."""
    page(c, FULL, 3.5)
    rng = np.random.default_rng(4)
    xs = np.linspace(0.2, 7.6, 24)
    edge = lambda y, a: [(x, y + a * float(v)) for x, v in zip(xs, np.convolve(rng.normal(size=26), [0.3, 0.4, 0.3], "valid"))]
    heights = [1.2, 2.3, 3.4, 4.6, 5.5, 6.7, 7.6]
    edges = [edge(h, 0.09) for h in heights]
    edges[-1] = edge(7.75, 0.3)
    shades = [tint(GREY, 0.45), tint(RED, 0.30), tint(RED, 0.12), tint(RED, 0.38), tint(RED, 0.20), tint(RED, 0.32)]
    c.polygon([(0.2, 0.75)] + edges[0] + [(7.6, 0.75)], fill=tint(BROWN, 0.55), color=None, layer=BACK)
    for k in range(6):
        c.polygon(edges[k] + edges[k + 1][::-1], fill=shades[k], color=None, layer=BACK)
        c.path(edges[k], color=tint(INK, 0.35), width=0.7)
    for x, y in rng.uniform((0.5, 2.6), (7.2, 7.2), (26, 2)):
        c.segment((x, y), (x + 0.35, y), color=tint(RED, 0.05), width=0.6)
    c.segment((0.2, 0.75), (7.6, 0.75), width=1.4)
    c.circle((1.0, 1.26), 0.08, fill=INK, layer=MARK)
    c.segment((1.0, 1.2), (1.0, 0.98), width=1.6, layer=MARK)
    c.segment((1.0, 1.0), (0.92, 0.76), width=1.2, layer=MARK)
    c.segment((1.0, 1.0), (1.08, 0.76), width=1.2, layer=MARK)
    words(c, 3.9, 0.35, "red sandstone above one grey layer")
    c.circle((6.4, 4.9), 0.16, color=INK, width=1.4, layer=MARK)
    c.segment((6.5, 5.03), (9.24, 6.59), color=INK, width=0.8, layer=MARK)
    c.segment((6.5, 4.77), (8.51, 2.42), color=INK, width=0.8, layer=MARK)
    c.circle((10.6, 4.2), 2.75, fill="white", color=INK, width=1.4, layer=FILL)
    grain(c, 10.6, 4.2, 1.75, seed=8, width=5.0)
    words(c, 10.6, 4.2, "clear quartz")
    words(c, 10.6, 6.3, "red skin", color=RED)
    words(c, 10.6, 0.95, "one grain, cut open")
    words(c, 10.6, 0.4, "skin drawn too thick", color=GREY)


@figure("e4-10-three-views-red-skin", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three panels. What you see: red sand grains that lie close together. What the particles do: on the quartz lies a skin in which iron ions with charge three plus stand between oxide ions. What you write: four iron ions with charge two plus, one oxygen molecule and four water molecules give two units of iron oxide Fe2O3 and eight hydrogen ions.")
def three_views(c):
    """E4, Chapter 10, fig:rbd-red-skin."""
    page(c, FULL, 2.9)
    edges = [(0.1, 3.9), (4.1, 8.4), (8.6, 13.36)]
    for (a, b), t in zip(edges, ("what you see", "what the ions do", "what you write")):
        card(c, a, 0.85, b, 6.6, color=PALE, fill="white", width=1.0)
        bold(c, (a + b) / 2, 7.0, t)
    for k, (x, y, r) in enumerate(((1.0, 5.4, 0.72), (2.4, 5.6, 0.62), (3.15, 4.5, 0.6), (1.85, 4.2, 0.75), (0.85, 3.1, 0.62), (2.9, 3.0, 0.75), (1.75, 2.1, 0.72), (3.2, 1.65, 0.5), (0.7, 1.75, 0.45))):
        grain(c, x, y, r, seed=20 + k, width=2.6)
    words(c, 2.0, 0.4, "red sand")
    rect(c, 4.15, 0.9, 8.35, 2.5, fill=QUARTZ)
    words(c, 6.25, 1.7, "quartz")
    for j in range(4):
        for k in range(6):
            x, y = 4.65 + 0.64 * k, 2.95 + 0.62 * j
            if (j + k) % 5 < 2:
                ball(c, x, y, 0.2, RED, k=0.05)
            else:
                ball(c, x, y, 0.3, OXYGEN, k=0.6)
    ball(c, 4.75, 6.0, 0.2, RED, k=0.05)
    words(c, 5.05, 6.0, ion(3), pos="right")
    ball(c, 6.6, 6.0, 0.3, OXYGEN, k=0.6)
    words(c, 7.0, 6.0, "O$^{2-}$", pos="right")
    words(c, 6.25, 0.4, "thin skin of oxide")
    x = 9.0
    lines(c, x, 5.7, ["4 " + ion(2) + " + O$_2$ + 4 H$_2$O"], step=0.6)
    way(c, (9.6, 5.25), (9.6, 4.45), color=INK)
    lines(c, x, 4.0, ["2 Fe$_2$O$_3$ + 8 H$^+$"], step=0.6)
    lines(c, x, 2.9, ["iron gives 4 electrons,", "O$_2$ takes 4 electrons"], step=0.55, color=GREY)
    words(c, 10.98, 0.4, "four irons for one O$_2$")


@figure("e4-10-three-colours-of-iron", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three stones side by side. Green: Fe2+ in silicates such as olivine and chlorite. Red: Fe3+ in hematite. Black: organic carbon and iron sulfide. Under each stands what it tells: no oxygen reached the iron, oxygen reached it, carbon used the oxygen.")
def three_colours(c):
    """E4, Chapter 10, fig:rbd-three-colours."""
    page(c, FULL, 2.6)
    rows = (("green", GREEN, ion(2) + " in silicates", ["Oxygen did not", "reach the iron."]),
            ("red", RED, ion(3) + " in hematite", ["Oxygen reached", "the iron."]),
            ("black", BLACK, "carbon, iron sulfide", ["Carbon was left,", "and it used the oxygen."]))
    for k, (name, color, what, tells) in enumerate(rows):
        x = 2.3 + 4.43 * k
        stone(c, x, 4.6, 1.35, color, seed=5 + k, k=0.2, edge=INK)
        words(c, x, 4.6, rf"\textbf{{{name}}}", color="white")
        words(c, x, 2.6, what)
        for j, t in enumerate(tells):
            words(c, x, 1.55 - 0.5 * j, t, color=GREY)
        if k:
            c.segment((x - 2.2, 0.8), (x - 2.2, 6.1), color=PALE, width=0.8)


@figure("e4-10-where-the-oxygen-went", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars of oxygen in units of 10 to the 18 kilograms. In the air 1.19. In the sulfate of the sea 2.5. In the banded iron of the Hamersley ranges 0.0014, a line too thin to see. For the red beds of all lands there is no good number.")
def where(c):
    """E4, Chapter 10, fig:rbd-where."""
    page(c, FULL, 2.6)
    rows = (("the air", 1.19, OXYGEN, "1.19"), ("sulfate in the sea", 2.5, SULFUR, "2.5"), ("banded iron of the Hamersley", 0.0014, RED, "0.0014"), ("red beds of all lands", None, GREY, "no good number"))
    x0, k = 5.6, 2.5
    for j, (name, v, color, text) in enumerate(rows):
        y = 5.5 - 1.15 * j
        words(c, x0 - 0.25, y, name, pos="left")
        if v is None:
            words(c, x0 + 0.2, y, text, pos="right", color=GREY)
            continue
        rect(c, x0, y - 0.33, x0 + max(k * v, 0.03), y + 0.33, fill=tint(color, 0.25))
        words(c, x0 + k * v + 0.2, y, text, pos="right")
    c.segment((x0, 1.5), (x0, 6.1), width=1.0)
    for v in (0, 1, 2, 3):
        c.segment((x0 + k * v, 1.5), (x0 + k * v, 1.38), width=0.8)
        words(c, x0 + k * v, 1.05, str(v), size="footnotesize", tick=True)
    c.segment((x0, 1.5), (x0 + 3 * k, 1.5), width=1.0)
    words(c, x0 + 1.5 * k, 0.4, "mass of oxygen, in " + ten(18) + " kg")


@figure("e4-10-leaf-and-rust", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="A leaf makes one unit of plant matter and one oxygen molecule. Upper way: the leaf rots, takes the oxygen back, and nothing is left over. Lower way: the leaf is buried in mud. The oxygen molecule is left over. It stays in the air, or it turns four iron ions from two plus to three plus.")
def leaf_and_rust(c):
    """E4, Chapter 10, fig:rbd-leaf-and-rust."""
    page(c, FULL, 2.8)
    leaf(c, 1.1, 4.3, 0.75, 20)
    words(c, 1.4, 2.65, "CH$_2$O and O$_2$")
    way(c, (2.7, 4.2), (4.0, 5.3), color=BROWN)
    way(c, (2.7, 3.2), (4.0, 2.1), color=BLACK)
    card(c, 4.2, 4.5, 13.3, 6.6, color=BROWN, fill=tint(BROWN, 0.9), width=1.2)
    bold(c, 4.5, 6.05, "The leaf rots", pos="right")
    words(c, 4.5, 5.2, "It takes its O$_2$ back. Nothing is left over.", pos="right")
    card(c, 4.2, 0.4, 13.3, 4.0, color=BLACK, fill=tint(BLACK, 0.93), width=1.2)
    bold(c, 4.5, 3.45, "The leaf is buried", pos="right")
    rect(c, 4.5, 0.65, 6.9, 1.6, fill=tint(BLACK, 0.45))
    leaf(c, 5.2, 1.13, 0.4, 5)
    leaf(c, 6.2, 1.13, 0.4, -10)
    words(c, 5.7, 2.15, "mud over it")
    way(c, (7.2, 2.0), (8.3, 2.7), color=OXYGEN)
    way(c, (7.2, 1.6), (8.3, 1.2), color=RED)
    words(c, 8.5, 2.75, "one O$_2$ stays in the air,", pos="right", color=OXYGEN)
    words(c, 8.5, 2.0, "or it turns", pos="right")
    words(c, 8.5, 1.2, "4 " + ion(2) + " into 4 " + ion(3), pos="right", color=RED)


@figure("e4-10-check-oxygen-in-two-stones", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two stones with a label each. Stone A, red: in one kilogram 60 grams of Fe2O3 and 10 grams of FeO. Stone B, green: in one kilogram 10 grams of Fe2O3 and 54 grams of FeO.")
def two_stones(c):
    """E4, Chapter 10, fig:rbd-check-two-stones."""
    page(c, FULL, 2.4)
    for x, name, color, seed, a, b in ((1.7, "A", RED, 5, 60, 10), (8.5, "B", GREEN, 6, 10, 54)):
        stone(c, x, 3.4, 1.25, color, seed=seed, k=0.2, edge=INK)
        words(c, x, 3.4, rf"\textbf{{{name}}}", color="white")
        card(c, x + 1.5, 2.1, x + 4.75, 4.75, color=color, fill="white", width=1.2)
        words(c, x + 3.12, 4.25, "in 1 kg")
        for j, (f, v) in enumerate((("Fe$_2$O$_3$", a), ("FeO", b))):
            words(c, x + 1.75, 3.45 - 0.75 * j, f, pos="right")
            words(c, x + 4.5, 3.45 - 0.75 * j, f"{v} g", pos="left")
    words(c, W / 2, 0.8, "invented stones, made from the same melt", color=GREY)


@figure("e4-10-error-oxygen-in-the-stone-is-a-gas", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left, crossed out: a stone with bubbles of oxygen gas in it. Right: oxide ions in close rows with small metal ions between them that hold them. There is no gas.")
def not_a_gas(c):
    """E4, Chapter 10, fig:rbd-error-gas."""
    page(c, FULL, 2.4)
    stone(c, 3.2, 3.6, 1.9, GREY, seed=11, k=0.55, edge=INK)
    for x, y in ((2.4, 4.3), (3.6, 4.5), (4.2, 3.5), (3.0, 3.4), (2.2, 3.0), (3.7, 2.6)):
        c.circle((x, y), 0.3, fill="white", color=OXYGEN, width=1.0, layer=MARK)
        words(c, x, y, "O$_2$", size="footnotesize", color=OXYGEN)
    cross(c, 5.4, 5.2, 0.3)
    words(c, 3.2, 0.8, "bubbles of gas in the stone")
    for j in range(5):
        for k in range(8):
            ball(c, 7.9 + 0.62 * k + 0.31 * (j % 2), 2.0 + 0.62 * j, 0.31, OXYGEN, k=0.6)
    for j in range(4):
        for k in range(7):
            if (k + 2 * j) % 3:
                ball(c, 8.21 + 0.62 * k + 0.31 * (j % 2), 2.31 + 0.62 * j, 0.13, RED if (k + j) % 2 else METAL, k=0.0)
    words(c, 10.2, 0.8, "oxide ions, held by metal ions")
    words(c, 10.2, 5.4, "no gas", color=OXYGEN)


@figure("e4-10-pyrite-in-the-rain", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="Pyrite, FeS2, meets oxygen and water. Three things come out. The iron ends as yellow-orange mud. The sulfur ends as sulfate, which stays in the water. The hydrogen ions stay in the water too, and the water is acid.")
def pyrite(c):
    """E4, Chapter 10, fig:rbd-pyrite."""
    page(c, FULL, 2.8)
    for x, y, s in ((1.0, 3.2, 1.15), (2.0, 2.7, 0.95), (1.75, 3.75, 0.8)):
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint(SULFUR, 0.35), color=INK, width=1.2, layer=FILL)
        c.polygon([(x, y + s), (x + s, y + s), (x + 1.3 * s, y + 1.25 * s), (x + 0.3 * s, y + 1.25 * s)], fill=tint(SULFUR, 0.6), color=INK, width=1.2, layer=FILL)
        c.polygon([(x + s, y), (x + 1.3 * s, y + 0.25 * s), (x + 1.3 * s, y + 1.25 * s), (x + s, y + s)], fill=tint(SULFUR, 0.05), color=INK, width=1.2, layer=FILL)
    words(c, 2.0, 1.95, "pyrite, FeS$_2$")
    words(c, 2.0, 5.95, "O$_2$ and water", color=WATER)
    way(c, (2.0, 5.65), (2.0, 5.1), color=WATER)
    rows = (("iron", BROWN, "yellow and orange mud, Fe(OH)$_3$", 5.6), ("sulfur", SULFUR, "SO$_4^{2-}$, stays in the water", 3.75), ("hydrogen ions", BAD, "H$^+$ stays, and the water is acid", 1.9))
    for name, color, text, y in rows:
        way(c, (3.8, 3.75), (5.3, y), color=color)
        card(c, 5.5, y - 0.72, 13.3, y + 0.72, color=color, fill=tint(color, 0.9), width=1.2)
        bold(c, 5.8, y + 0.28, name, pos="right")
        words(c, 5.8, y - 0.3, text, pos="right")
    waves(c, 0.4, 13.0, 0.55)
