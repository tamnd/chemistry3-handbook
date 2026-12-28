"""E4, Chapter 6: rocks as the eye sees them. All rocks here are drawn and not copied from a photograph."""

from _e4_gba import (
    BAD,
    CARBON,
    FILL,
    FULL,
    GARNET,
    GREY,
    INK,
    KY,
    LEAF,
    MARK,
    MICA,
    PLAG,
    W,
    ball,
    blade,
    bold,
    card,
    cross,
    figure,
    garnet,
    lines,
    math,
    np,
    page,
    rect,
    tint,
    way,
    words,
)

ROCK = "#8B929C"


def schist(c, x0, y0, x1, y1, seed=3, n=60, color=MICA):
    """Thin plates of mica that all lie one way, on grey ground."""
    rng = np.random.default_rng(seed)
    rect(c, x0, y0, x1, y1, color=GREY, fill=tint(ROCK, 0.6), width=0.9)
    for _ in range(n):
        long = float(rng.uniform(0.2, 0.5))
        u, v = float(rng.uniform(x0 + 0.1, x1 - long - 0.1)), float(rng.uniform(y0 + 0.1, y1 - 0.1))
        c.segment((u, v), (u + long, v + 0.05), color=tint(color, 0.35), width=1.2, layer=FILL)


@figure("e4-06-opening-red-grain-in-a-cliff", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A mountain with a round window into its grey rock. In the window lie red grains of garnet, blue blades of kyanite and pale feldspar. Beside the mountain a scale goes down to 31 kilometres, where the rock once was, at 650 °C.")
def opening(c):
    """E4, Chapter 6, fig:gba-opening."""
    page(c, FULL, 3.1)
    c.polygon([(0.2, 4.6), (1.5, 6.1), (2.2, 5.8), (3.7, 7.5), (4.6, 6.5), (5.3, 6.8), (6.9, 4.6)], fill=tint(ROCK, 0.55), color=INK, width=1.2, layer=FILL)
    c.polygon([(3.05, 6.76), (3.7, 7.5), (4.24, 6.9), (3.9, 6.95), (3.6, 6.75), (3.4, 6.95)], fill="white", color=INK, width=0.9, layer=FILL)
    c.segment((0.1, 4.6), (13.3, 4.6), color=INK, width=1.0)
    words(c, 0.2, 7.4, "today", pos="right", color=GREY)
    way(c, (11.9, 4.6), (11.9, 0.75), color=GARNET, width=1.6)
    for y, t in ((3.4, "10 km"), (2.2, "20 km"), (0.88, "31 km")):
        c.segment((11.75, y), (12.05, y), color=GARNET, width=1.0)
        words(c, 12.2, y, t, pos="right", size="footnotesize")
    words(c, 11.4, 1.0, "once here, at 650 °C", pos="left")
    x, y, r = 3.4, 2.35, 2.1
    c.circle((x, y), r, color=INK, fill=tint(ROCK, 0.62), width=1.4, layer=FILL)
    c.segment((3.4, 5.3), (3.4, 4.5), color=INK, width=1.0, dash="dashed")
    for u, v, s, k in ((-1.15, 0.75, 0.33, 1), (0.95, 1.0, 0.4, 2), (-0.35, -1.45, 0.36, 3), (1.35, -0.45, 0.3, 4), (-1.55, -0.45, 0.24, 5)):
        c.polygon([(x + u + s * (1 + 0.2 * math.sin(k + i)) * math.cos(1.05 * i), y + v + 0.7 * s * math.sin(1.05 * i)) for i in range(6)], fill=tint(PLAG, 0.55), color=PLAG, width=0.9, layer=FILL)
    garnet(c, x - 0.35, y + 0.25, 0.62)
    garnet(c, x + 0.75, y - 0.95, 0.42, seed=10)
    garnet(c, x + 0.1, y + 1.45, 0.34, seed=20)
    blade(c, x + 0.95, y + 0.25, 1.2, 0.26, 0.5)
    blade(c, x - 1.05, y - 1.05, 1.1, 0.24, -0.5)
    blade(c, x - 1.35, y + 0.2, 0.7, 0.18, 1.2)
    for v, name, color, u in ((3.55, "garnet", GARNET, -0.35 + 0.62), (2.55, "kyanite", KY, 1.5), (1.55, "feldspar", "#3F7196", 1.62)):
        c.segment((5.75, v), (x + u, {"garnet": y + 0.5, "kyanite": y + 0.52, "feldspar": y - 0.5}[name]), color=GREY, width=0.8, layer=MARK)
        words(c, 5.85, v, name, pos="right", color=color)


@figure("e4-06-three-views-garnet", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three cards. What you see: red grains in a grey rock. What the ions do: iron, magnesium or calcium sits in a large seat with eight oxygen neighbours, aluminium in a small one with six. What you write: three anorthite become grossular, two kyanite and quartz.")
def three_views(c):
    """E4, Chapter 6, fig:gba-three-views."""
    page(c, FULL, 2.75)
    for i, title in enumerate(("what you see", "what the ions do", "what you write")):
        x = 0.1 + 4.46 * i
        card(c, x, 0.1, x + 4.3, 6.85)
        words(c, x + 2.15, 6.4, title, color=GREY)
    schist(c, 0.5, 1.4, 4.0, 5.9)
    for u, v, r in ((1.3, 4.8, 0.45), (2.7, 4.1, 0.6), (1.6, 2.7, 0.5), (3.3, 2.3, 0.4)):
        garnet(c, u, v, r)
    words(c, 2.25, 0.75, "red grains in grey rock")
    for y, n, r, name, color in ((4.75, 8, 0.36, "Ca", GARNET), (2.55, 6, 0.28, "Al", "#64748B")):
        for j in range(n):
            a = 2 * math.pi * j / n + 0.3
            ball(c, 5.95 + 0.82 * math.cos(a), y + 0.82 * math.sin(a), 0.17, "#B4442B", k=0.75)
        ball(c, 5.95, y, r, color, name, k=0.6, size="footnotesize")
    lines(c, 7.05, 5.15, ["8 oxygen:", "Fe, Mg or", "Ca"], step=0.46)
    lines(c, 7.05, 2.7, ["6 oxygen:", "Al"], step=0.46)
    words(c, 6.71, 0.75, "two kinds of seats")
    lines(c, 11.17, 5.6, ["3 CaAl$_2$Si$_2$O$_8$"], pos="center")
    way(c, (11.17, 5.2), (11.17, 4.6))
    lines(c, 11.17, 4.15, ["Ca$_3$Al$_2$Si$_3$O$_{12}$", "+ 2 Al$_2$SiO$_5$", "+ SiO$_2$"], step=0.6, pos="center")
    words(c, 11.17, 1.75, "302 cm³ become", color=INK)
    words(c, 11.17, 1.25, "236 cm³", color=INK)
    words(c, 11.17, 0.6, "a pressure gauge", color=GREY)


@figure("e4-06-clay-becomes-schist", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four rocks made from one mud. Slate, very fine grains. Phyllite, fine and shining. Schist, with mica that the eye can see and a garnet. Gneiss, with light and dark bands. An arrow below says: hotter.")
def clay_becomes_schist(c):
    """E4, Chapter 6, fig:gba-clay-becomes-schist."""
    page(c, FULL, 2.35)
    rng = np.random.default_rng(5)
    for i, (name, note) in enumerate((("slate", "very fine, splits"), ("phyllite", "fine, with a shine"), ("schist", "mica you can see"), ("gneiss", "light and dark bands"))):
        x = 0.1 + 3.36 * i
        rect(c, x, 2.35, x + 3.15, 5.2, color=GREY, fill=tint(CARBON if i == 0 else ROCK, (0.45, 0.45, 0.65, 0.8)[i]), width=1.0)
        if i < 2:
            for k in range(11):
                c.segment((x + 0.05, 2.55 + 0.25 * k), (x + 3.1, 2.6 + 0.25 * k + 0.03 * i), color=(CARBON, "#E5E7EB")[i], width=(0.6, 1.1)[i], layer=FILL)
        elif i == 2:
            schist(c, x, 2.35, x + 3.15, 5.2, n=70)
            garnet(c, x + 1.0, 3.3, 0.33)
            garnet(c, x + 2.2, 4.3, 0.42)
        else:
            u = np.linspace(x, x + 3.15, 24)
            for k in range(5):
                low = [(float(p), 2.5 + 0.55 * k + 0.1 * math.sin(2.2 * float(p) + 0.4 * k)) for p in u]
                high = [(p, q + 0.22 + 0.04 * float(rng.uniform(-1, 1))) for p, q in low]
                c.polygon(low + high[::-1], fill=tint(CARBON, 0.3), color=None, layer=FILL)
        bold(c, x + 1.57, 5.6, name)
        words(c, x + 1.57, 1.9, note, size="footnotesize")
    way(c, (0.4, 1.2), (13.0, 1.2), color=GARNET, width=2.0)
    words(c, W / 2, 0.65, "one mud, and each step hotter and deeper", color=GARNET)


@figure("e4-06-error-it-was-born-here", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two pictures of one cliff. On the left the sentence made here, at the surface, with a red cross. On the right the same cliff with an arrow that comes from 31 kilometres below.")
def born_here(c):
    """E4, Chapter 6, fig:gba-error-it-was-born-here."""
    page(c, FULL, 2.4)
    for x in (0.2, 7.2):
        c.polygon([(x, 3.0), (x + 0.6, 4.6), (x + 2.6, 5.0), (x + 3.1, 3.0)], fill=tint(ROCK, 0.5), color=INK, width=1.2, layer=FILL)
        c.segment((x - 0.1, 3.0), (x + 6.0, 3.0), color=INK, width=1.0)
        for u, v in ((0.9, 3.8), (1.7, 4.3), (2.2, 3.5)):
            garnet(c, x + u, v, 0.24)
    words(c, 3.55, 4.5, "made here,", pos="right")
    words(c, 3.55, 4.02, "at the surface", pos="right")
    cross(c, 1.75, 1.75, 0.6)
    words(c, 1.75, 0.6, "the wrong picture", color=BAD)
    words(c, 10.55, 4.5, "found here,", pos="right")
    words(c, 10.55, 4.02, "made below", pos="right")
    way(c, (8.7, 0.55), (8.7, 2.9), color=GARNET, width=2.2)
    words(c, 9.0, 1.7, "31 km, slowly", pos="right", color=LEAF)
    words(c, 9.0, 0.6, "650 °C, 0.9 GPa", pos="right")


@figure("e4-06-rims-tell-the-way-back", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A large garnet cut through the middle, with a core, a ring and a thin rim. Beside it, the share of calcium: low in the core, 3 to 4 percent, high in the ring, 5 to 8 percent, and low again at the rim, 3 to 4 percent.")
def rims(c):
    """E4, Chapter 6, fig:gba-rims-tell-the-way-back."""
    page(c, FULL, 2.45)
    x, y = 3.0, 3.2
    for r, k in ((2.6, 0.6), (2.3, 0.05), (1.6, 0.6)):
        a = [math.radians(22.5 + 45 * i) for i in range(8)]
        c.polygon([(x + r * math.cos(t), y + r * math.sin(t)) for t in a], fill=tint(GARNET, k), color=GARNET, width=1.1, layer=FILL)
    words(c, x, y, "core")
    for v, name, share, told, k in ((5.2, "core", "3 to 4 \\% calcium", "grew first", 0.6), (3.7, "ring", "5 to 8 \\% calcium", "the highest pressure", 0.05), (2.2, "rim", "3 to 4 \\% calcium", "on the way up", 0.6)):
        rect(c, 6.4, v - 0.25, 6.9, v + 0.25, color=GARNET, fill=tint(GARNET, k))
        bold(c, 7.2, v, name, pos="right")
        words(c, 8.25, v, share, pos="right")
        words(c, 8.25, v - 0.48, told, pos="right", color=GREY)
    words(c, 6.4, 0.75, "share of the large seats, a gneiss in Austria", pos="right", size="footnotesize", color=GREY)
