"""P9, Chapter 14: the drawings. A leaf with its bill, three views, the way of a photon, two lamps, three molecules, two guests, two dishes."""

import random

from _p9_gma import (
    BACK,
    BAD,
    CAROTENE,
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    LEAF,
    PIGMENT,
    SPIN,
    STAR,
    VEIN,
    bold,
    card,
    figure,
    leaf,
    math,
    page,
    photon,
    ring,
    star,
    sun,
    tint,
    turn,
    wavy,
    way,
    words,
)

COLOURS = "real"                         # a leaf is green, a seedling in the dark is pale, light has its colour


@figure("p9-14-opening-a-bill", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="On the left a leaf hangs on a twig, and light from the Sun falls on it. On the right a paper bill with a torn lower edge. It says: for one molecule of gas, absorbed or arriving photons. The machine asks 8. A leaf in weak light pays 9.4. A house plant in strong light pays 127.")
def opening(c):
    """P9, Chapter 14, fig:gma-opening."""
    page(c, FULL, 2.7)
    sun(c, 0.95, 5.95, 0.42)
    c.path([(0.3, 1.6), (1.6, 1.9), (2.6, 2.6)], color="#7A5C3A", width=3.4)
    leaf(c, 4.0, 3.2, 1.65, 0.95, 27)
    for k in range(4):
        photon(c, (1.75 + 0.42 * k, 6.1 - 0.12 * k), (2.75 + 0.52 * k, 4.35 + 0.18 * k), (450, 540, 600, 670)[k], 1.8)
    x0, x1, top = 6.9, 13.1, 6.45
    teeth = [(x1 - (x1 - x0) * k / 16, 0.45 + (0.18 if k % 2 else 0)) for k in range(17)]
    c.polygon([(x0, top), (x1, top), *teeth], fill="#FBFAF4", color=INK, width=1.1, layer=BACK)
    words(c, 10.0, 5.95, bold("BILL FOR A LEAF"))
    words(c, 10.0, 5.4, "photons for one molecule", color=GREY)
    c.segment((x0 + 0.3, 5.05), (x1 - 0.3, 5.05), color=INK, width=0.8)
    for k, (a, b, n) in enumerate((("the machine", "for one $\\mathrm{O_2}$", "8"), ("leaves in weak light", "for one $\\mathrm{O_2}$", "9.4"), ("a house plant in strong light", "for one $\\mathrm{CO_2}$", "127"))):
        y = 4.5 - 1.3 * k
        words(c, x0 + 0.35, y, a, pos="right")
        words(c, x0 + 0.35, y - 0.45, b, pos="right", color=GREY)
        words(c, x1 - 0.4, y - 0.2, bold(n), pos="left", color=(DONE, DONE, BAD)[k], size="Large")


@figure("p9-14-three-views-a-leaf", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Left: a green leaf in the light. Middle: a piece of the wall of a green bag, with many green and a few orange pigments around one centre, and an electron leaves the centre. Right: an energy map with a ground level and an excited level, and four ways out: light, heat, another spin, and to the neighbour.")
def views(c):
    """P9, Chapter 14, fig:gma-three-views."""
    page(c, FULL, 2.7)
    leaf(c, 2.0, 3.5, 1.55, 0.95, 20)
    for k in range(3):
        photon(c, (0.7 + 0.6 * k, 6.3), (1.1 + 0.6 * k, 4.95), (450, 540, 670)[k], 1.8)
    words(c, 2.0, 0.5, "what you see")
    # the wall
    x0, x1 = 4.5, 8.5
    for y in (1.75, 5.05):
        for k in range(15):
            c.circle((x0 + 0.14 + k * (x1 - x0 - 0.28) / 14, y), 0.13, color=GREY, fill=tint(GREY, 0.7), width=0.7)
    c.polygon([(x0, 1.9), (x1, 1.9), (x1, 4.9), (x0, 4.9)], fill=tint(LEAF, 0.88), color=None, layer=BACK)
    r = random.Random(14)
    centre = (6.5, 3.4)
    spots = [(x0 + 0.4 + 0.53 * i + r.uniform(-0.07, 0.07), 2.3 + 0.55 * j + r.uniform(-0.06, 0.06)) for i in range(7) for j in range(5)]
    spots = [p for p in spots if math.dist(p, centre) > 0.62 and not (abs(p[0] - 6.5) < 0.3 and p[1] > 3.4)]
    for k, p in enumerate(spots):
        orange = k % 7 == 3
        c.circle(p, 0.14, color="#92400E" if orange else VEIN, fill=tint(CAROTENE, 0.25) if orange else tint(PIGMENT, 0.4), width=0.7)
    c.circle(centre, 0.42, color=DONE, fill=tint(DONE, 0.75), width=1.6)
    star(c, *centre, 0.26)
    way(c, (6.5, 3.87), (6.5, 5.85), color=GLOW, width=1.8)
    words(c, 6.65, 5.75, "an electron", pos="right", color=GLOW)
    words(c, 6.5, 0.5, "what is there")
    # the map
    c.segment((9.2, 1.4), (12.9, 1.4), color=INK, width=2.4)
    c.segment((9.2, 5.0), (12.9, 5.0), color=INK, width=2.4)
    words(c, 11.0, 5.4, "excited chlorophyll")
    c.arrow((9.55, 4.95), (9.55, 1.5), color=GLOW, width=2.0)
    words(c, 9.7, 2.0, "light", pos="right", color=GLOW)
    wavy(c, (10.75, 4.95), (10.75, 1.5), color=HEAT, width=1.5, turns=7)
    words(c, 10.95, 2.0, "heat", pos="right", color=HEAT)
    turn(c, (11.25, 4.9), (12.0, 3.75))
    words(c, 11.95, 3.45, "other spin", color=SPIN)
    way(c, (12.35, 4.95), (13.25, 4.05), color=DONE, width=2.0)
    words(c, 13.3, 2.75, "to the", pos="left", color=DONE)
    words(c, 13.3, 2.3, "neighbour", pos="left", color=DONE)
    c.segment((12.9, 3.0), (13.15, 3.9), color=DONE, width=0.6)
    words(c, 11.0, 0.5, "what the map says")


@figure("p9-14-leaf-with-chapter-numbers", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="The way of one photon on a pale leaf. Four cards in a row: it is taken, Chapter 1. It falls to the ground floor, Chapter 2. It jumps from pigment to pigment, Chapter 7. An electron moves, Chapter 8. An arrow leads on to the count of oxygen, Chapter 5. Below the third card two losses go down: a glow, Chapter 3, and a triplet, Chapter 4.")
def chapters(c):
    """P9, Chapter 14, fig:gma-chapter-numbers."""
    page(c, FULL, 2.9)
    leaf(c, 6.6, 4.15, 6.35, 2.9, fill=tint(LEAF, 0.72), edge=tint(VEIN, 0.45), veins=False, layer=BACK)
    photon(c, (0.35, 6.9), (1.75, 5.1), 600, 2.2)
    words(c, 1.35, 6.75, "a photon", pos="right")
    cards = ((1.3, ("it is", "taken"), "1", INK), (4.0, ("it falls to the", "ground floor"), "2", HEAT), (6.7, ("the energy", "jumps"), "7", STAR), (9.4, ("an electron", "moves"), "8", DONE))
    for x, (a, b), n, hue in cards:
        card(c, x, 3.4, x + 2.35, 5.0, color=hue, width=1.3)
        words(c, x + 1.17, 4.65, a)
        words(c, x + 1.17, 4.22, b)
        words(c, x + 1.17, 3.73, "Chapter " + n, color=hue)
        if n != "8":
            way(c, (x + 2.4, 4.2), (x + 2.67, 4.2), color=INK, width=1.4)
    way(c, (10.6, 3.35), (10.6, 1.85), color=DONE, width=1.6)
    card(c, 9.2, 0.35, 13.1, 1.75, color=DONE, width=1.3)
    words(c, 11.15, 1.35, "how many $\\mathrm{O_2}$ for a photon?")
    words(c, 11.15, 0.75, "Chapter 5", color=DONE)
    c.arrow((7.4, 3.35), (6.0, 1.85), color=GLOW, width=1.8)
    card(c, 4.6, 0.35, 6.8, 1.75, color=GLOW, width=1.3)
    words(c, 5.7, 1.35, "a red glow")
    words(c, 5.7, 0.75, "Chapter 3", color=GLOW)
    turn(c, (8.2, 3.35), (8.0, 1.85))
    card(c, 7.0, 0.35, 9.0, 1.75, color=SPIN, width=1.3)
    words(c, 8.0, 1.35, "a triplet")
    words(c, 8.0, 0.75, "Chapter 4", color=SPIN)


@figure("p9-14-check-red-or-blue", size=(0.9 * FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two equal leaves. Six red arrows fall on the left one, light of 660 nanometres, 181 kilojoules for a mole. Six blue arrows fall on the right one, light of 450 nanometres, 266 kilojoules for a mole.")
def lamps(c):
    """P9, Chapter 14, fig:gma-check-red-blue."""
    page(c, 0.9 * FULL, 2.5)
    for x, nm, name, e in ((3.0, 660, "red, 660 nm", 181), (9.1, 450, "blue, 450 nm", 266)):
        words(c, x, 5.9, bold(name))
        for k in range(6):
            photon(c, (x - 1.5 + 0.6 * k, 5.45), (x - 1.5 + 0.6 * k, 3.35), nm, 2.2)
        leaf(c, x, 2.4, 2.0, 0.85)
        words(c, x, 1.05, "6 photons taken")
        words(c, x, 0.5, f"{e} kJ for a mole of them", color=GREY)


@figure("p9-14-carotene-puts-it-out", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Three molecules in a row with their excited levels. In the middle a triplet chlorophyll. An arrow to the left leads to oxygen, which becomes singlet oxygen and attacks fats, proteins and pigments. An arrow to the right leads to a carotenoid with a lower level, and from there a wavy arrow goes down: heat.")
def carotene(c):
    """P9, Chapter 14, fig:gma-carotene. The heights are drawn."""
    page(c, FULL, 2.7)
    for x, name, y, up, hue in ((2.2, "oxygen", 3.9, "singlet oxygen", BAD), (6.7, "chlorophyll", 5.0, "triplet", SPIN), (11.0, "carotenoid", 3.4, "its triplet", CAROTENE)):
        c.segment((x - 1.1, 1.3), (x + 1.1, 1.3), color=INK, width=2.4)
        c.segment((x - 1.1, y), (x + 1.1, y), color=hue, width=2.4)
        words(c, x, 0.75, bold(name))
        words(c, x, y + 0.38, up, color=hue)
    star(c, 6.7, 5.0, 0.2)
    way(c, (5.5, 4.85), (3.4, 4.0), color=BAD, width=2.0)
    words(c, 4.65, 3.95, "harm", pos="right", color=BAD)
    way(c, (7.9, 4.85), (9.8, 3.5), color=DONE, width=2.4)
    words(c, 9.0, 4.65, "help", pos="right", color=DONE)
    wavy(c, (11.0, 3.3), (11.0, 1.4), color=HEAT, width=1.6, turns=5)
    words(c, 11.25, 2.3, "heat", pos="right", color=HEAT)
    words(c, 2.2, 5.9, "attacks fats, proteins", color=BAD)
    words(c, 2.2, 5.45, "and pigments", color=BAD)
    way(c, (2.2, 4.62), (2.2, 5.15), color=BAD, width=1.5)
    words(c, 11.0, 5.9, "then it is as before", color=DONE)


@figure("p9-14-wrong-gas", size=(0.95 * FULL, 2.7), aspect="auto", kind="drawing",
        alt="In the middle the enzyme RuBisCO with a pocket. From above a molecule of carbon dioxide comes in, and an arrow leads to sugar: the plant gains carbon. From below a molecule of oxygen comes in, and an arrow leads to: costs energy, and carbon goes off again.")
def guests(c):
    """P9, Chapter 14, fig:gma-wrong-gas."""
    page(c, 0.95 * FULL, 2.7)
    c.circle((5.6, 3.35), 1.35, color=GREY, fill=tint(GREY, 0.75), width=1.3)
    c.polygon([(3.95, 3.95), (5.0, 3.35), (3.95, 2.75)], fill="white", color=None)
    c.path([(4.45, 4.03), (5.0, 3.35), (4.45, 2.67)], color=GREY, width=1.3)
    words(c, 6.0, 3.35, bold("RuBisCO"))

    def atoms(x, y, kinds):
        for k, a in enumerate(kinds):
            u = x + 0.5 * (k - (len(kinds) - 1) / 2)
            c.circle((u, y), 0.32, color="#7F1D1D" if a == "O" else INK, fill=tint("#DC2626", 0.45) if a == "O" else tint(INK, 0.55), width=1.0)
            words(c, u, y, a)

    atoms(1.5, 5.2, "OCO")
    atoms(1.5, 1.5, "OO")
    words(c, 1.5, 5.95, "carbon dioxide")
    words(c, 1.5, 0.8, "oxygen")
    way(c, (2.45, 4.85), (4.35, 3.65), color=DONE, width=2.0)
    way(c, (2.2, 1.8), (4.35, 3.05), color=BAD, width=2.0)
    way(c, (6.75, 4.2), (8.3, 5.0), color=DONE, width=2.0)
    way(c, (6.75, 2.5), (8.3, 1.8), color=BAD, width=2.0)
    words(c, 8.5, 5.25, bold("sugar"), pos="right", color=DONE)
    words(c, 8.5, 4.75, "the plant gains carbon", pos="right")
    words(c, 8.5, 1.85, bold("costs energy"), pos="right", color=BAD)
    words(c, 8.5, 1.35, "and carbon goes off again", pos="right")


def seedling(c, x, y, high, green, bend=0.0):
    """A seedling of cress: a stem and two first leaves, open and green or folded and yellow."""
    stem = "#7BAF5F" if green else "#E7DFB6"
    pts = [(x + bend * math.sin(math.pi * s) + 0.25 * bend * s, y + high * s) for s in [k / 12 for k in range(13)]]
    c.path(pts, color="#8A7F4A" if not green else VEIN, width=2.6)
    c.path(pts, color=stem, width=1.6)
    u, v = pts[-1]
    if green:
        for s in (-1, 1):
            leaf(c, u + 0.2 * s, v + 0.07, 0.2, 0.11, 20 * s, veins=False)
    else:
        for s in (-1, 1):
            leaf(c, u + 0.045 * s, v + 0.09, 0.11, 0.055, 90 - 14 * s, fill="#EBD35A", edge="#8A7F4A", veins=False)


@figure("p9-14-light-and-dark-cress", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two flat dishes on wet paper after seven days, as expected. On the left, in the light: short green seedlings with open leaves. On the right, under a box that is drawn cut open: long thin pale seedlings with small yellow folded leaves, some of them lean over.")
def cress(c):
    """P9, Chapter 14, fig:gma-cress. An estimate, and the lengths are drawn."""
    page(c, FULL, 2.7)
    r = random.Random(7)
    for x, title in ((3.3, "in the light"), (10.0, "under a box")):
        c.polygon([(x - 2.2, 1.0), (x + 2.2, 1.0), (x + 2.35, 1.6), (x - 2.35, 1.6)], fill=tint("#93C5FD", 0.75), color=INK, width=1.1)
        c.polygon([(x - 2.1, 1.12), (x + 2.1, 1.12), (x + 2.15, 1.35), (x - 2.15, 1.35)], fill="white", color=GREY, width=0.7)
        words(c, x, 0.45, bold(title))
    for k in range(9):
        x = 1.45 + 0.46 * k
        seedling(c, x, 1.35, 1.25 + r.uniform(-0.15, 0.2), True, r.uniform(-0.04, 0.04))
        seedling(c, x + 6.7, 1.35, 3.1 + r.uniform(-0.45, 0.4), False, r.uniform(-0.28, 0.28))
    for k in range(3):
        photon(c, (0.6 + 0.9 * k, 6.1), (1.3 + 0.9 * k, 4.6), (450, 560, 660)[k], 1.8)
    words(c, 4.4, 5.2, "short, green,")
    words(c, 4.4, 4.75, "leaves open")
    c.path([(7.3, 0.95), (7.3, 5.9), (12.7, 5.9), (12.7, 0.95)], color="#A47C48", width=4.0)
    words(c, 10.0, 5.45, "long, thin, pale, leaves folded")
    ring(c, 0.45, 0.45, color=GREY)
    words(c, 0.7, 0.45, "estimate", pos="right", color=GREY)
