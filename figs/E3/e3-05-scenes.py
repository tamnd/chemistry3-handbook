"""E3, Chapter 5, the pictures: the two powders, a crust in three views, the map of the roads, a cold store and the ladder of the evidence."""

import random

from _e3_05 import (
    ACID,
    COMPUTED,
    FULL,
    GREY,
    INK,
    MARK,
    NITRO,
    PROTEIN,
    RIGHT,
    SUGAR,
    WATER,
    WRONG,
    W,
    bent,
    card,
    coil,
    cross,
    draw,
    drop,
    figure,
    heap,
    hexagon,
    hook,
    lines,
    math,
    np,
    page,
    shade,
    smell,
    tint,
    way,
    words,
)

PALE = "mutedtext"
BROWN = "#7A4519"
NEEDS = ("malt", "flowers", "potato", "nuts", "butter", "caramel")


@figure("e3-05-opening-two-powders", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two white heaps with the names glucose and glycine on the left, and one brown heap on the right with a cloud over it. In the cloud stand the "
            "words malt, flowers, potato, nuts, butter and caramel. The arrow between them says warmth and a little water.")
def opening(c):
    """E3, Chapter 5, fig:mad-opening."""
    page(c, FULL, 2.5)
    heap(c, 1.5, 1.3, 2.1, 1.0, "white")
    heap(c, 4.0, 1.3, 2.1, 1.0, "white")
    c.segment((0.3, 1.3), (5.2, 1.3), color=GREY, width=1.2)
    words(c, 1.5, 0.8, "glucose")
    words(c, 4.0, 0.8, "glycine")
    words(c, 2.75, 3.0, "no colour, no smell", color=PALE)
    way(c, (5.65, 1.8), (7.75, 1.8))
    words(c, 6.7, 2.25, "warmth")
    words(c, 6.7, 1.35, "a little water", color=WATER)
    heap(c, 10.4, 1.3, 3.0, 1.15, shade(4))
    c.segment((8.4, 1.3), (12.4, 1.3), color=GREY, width=1.2)
    words(c, 10.4, 0.8, "brown")
    for x, y, r in ((8.7, 4.3, 0.62), (9.6, 4.85, 0.75), (10.75, 5.0, 0.8), (11.85, 4.75, 0.72), (12.5, 4.15, 0.62), (11.6, 3.75, 0.62), (10.4, 3.65, 0.68), (9.3, 3.75, 0.62)):
        c.circle((x, y), r, fill="#F3F4F6", color="#F3F4F6", width=0.5, layer=0)
    c.circle((10.6, 4.3), 1.05, fill="#F3F4F6", color="#F3F4F6", width=0.5, layer=0)
    smell(c, 10.4, 2.5, 0.75)
    for (x, y), t in zip(((9.35, 4.85), (11.75, 4.85), (9.0, 4.15), (10.6, 4.4), (12.1, 4.15), (10.55, 3.7)), NEEDS, strict=True):
        words(c, x, y, t)


@figure("e3-05-three-views-a-crust", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three panels. Left, a brown loaf with waves of smell. In the middle, hexagons of sugar and coils of protein, and one open sugar beside an amino "
            "group. Right, R-CH=O and H2N-R prime give R-CH=N-R prime and water.")
def three_views(c):
    """E3, Chapter 5, fig:mad-three-views."""
    page(c, FULL, 2.75)
    panels = ((0.1, 3.5), (3.8, 8.3), (8.6, W - 0.1))
    for (a, b), name in zip(panels, ("what you see", "what meets there", "what you write"), strict=True):
        card(c, a, 0.2, b, 6.2, fill="#F9FAFB")
        words(c, (a + b) / 2, 6.55, name)
    loaf = [(1.8 + 1.25 * math.copysign(abs(math.cos(t)) ** 0.6, math.cos(t)), 2.3 + 1.25 * max(math.sin(t), 0) ** 0.7) for t in np.linspace(0, math.pi, 60)]
    c.polygon([(3.05, 1.7), *loaf, (0.55, 1.7)], fill=shade(3.6), color=INK, width=1.0)
    for x in (1.2, 1.8, 2.4):
        c.path([(x - 0.18, 2.7), (x + 0.12, 3.25)], color=shade(1.2), width=2.6)
    smell(c, 1.8, 4.0, 0.9)
    words(c, 1.8, 0.75, "brown, and a smell")
    for x, y in ((4.35, 5.6), (7.7, 5.5), (4.4, 2.0), (7.6, 1.9), (5.9, 1.75)):
        hexagon(c, x, y, 0.24)
    coil(c, 6.1, 5.6, 1.7, 7, 0.16)
    coil(c, 6.0, 2.55, 1.5, 6, 0.16)
    c.path([(4.35, 4.0), (4.62, 4.18), (4.9, 4.0), (5.18, 4.18), (5.45, 4.0)], color=SUGAR, width=1.8)
    c.circle((5.45, 4.0), 0.13, fill=WRONG, color=WRONG, width=0.5, layer=MARK)
    coil(c, 7.45, 4.0, 1.2, 5, 0.16)
    c.circle((6.68, 4.0), 0.13, fill=NITRO, color=NITRO, width=0.5, layer=MARK)
    way(c, (6.45, 4.0), (5.72, 4.0), GREY, 1.0)
    words(c, 5.0, 4.55, "open sugar", color=SUGAR)
    words(c, 7.3, 4.55, "amine", color=PROTEIN)
    words(c, 6.05, 0.75, "an end meets an amine")
    x = (8.6 + W - 0.1) / 2
    words(c, x, 5.0, r"R$-$CH$=$O $+$ H\textsubscript{2}N$-$R$'$")
    c.arrow((x, 4.55), (x, 3.75), color=INK, width=1.1)
    words(c, x, 3.3, r"R$-$CH$=$N$-$R$'$ $+$ H\textsubscript{2}O")
    words(c, x, 2.3, "an imine", color=PALE)
    words(c, x, 0.75, "the first step")


@figure("e3-05-two-ways-to-brown", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two roads. Above, sugar and amine lead to a brown field with nitrogen in it. Below, sugar and strong heat lead to a brown field without nitrogen. "
            "Both roads go on to one dark grey field on the right, coal, with an arrow that says far more heat.")
def two_ways(c):
    """E3, Chapter 5, fig:mad-two-ways."""
    page(c, FULL, 2.35)
    for y, two in ((4.55, True), (1.75, False)):
        hexagon(c, 0.7 if two else 1.3, y, 0.3)
        words(c, 0.7 if two else 1.3, y - 0.6, "sugar", color=SUGAR)
        if two:
            words(c, 1.4, y, "$+$")
            coil(c, 2.35, y, 1.2, 5, 0.18)
            words(c, 2.35, y - 0.6, "amine", color=PROTEIN)
        way(c, (3.3, y), (5.7, y))
        words(c, 4.5, y + 0.35, "Maillard reaction" if two else "caramelization")
        words(c, 4.5, y - 0.35, "warm, or for months" if two else "hot, no partner", color=PALE)
        card(c, 6.0, y - 0.65, 9.1, y + 0.65, fill=shade(3 if two else 2.8), color=INK)
        words(c, 7.55, y + 0.22, "C, H, O and N" if two else "C, H, O")
        words(c, 7.55, y - 0.22, "in the brown")
        way(c, (9.35, y - (0.2 if two else -0.2)), (11.0, y - (0.95 if two else -0.95)), GREY)
    words(c, 11.1, 5.0, "far more heat", color=PALE)
    card(c, 11.2, 2.4, 13.2, 3.9, fill="#4B5563", color=INK)
    c.text((12.2, 3.35), r"\strut coal", color="white", gap=0)
    c.text((12.2, 2.9), r"\strut nearly all C", color="white", gap=0)


@figure("e3-05-three-stages", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three fields in a row. The first is white: sugar and amine become the Amadori product. The second is yellow: it falls into small pieces, and waves "
            "of smell rise. The third is brown: the pieces have joined to long chains.")
def stages(c):
    """E3, Chapter 5, fig:mad-three-stages."""
    page(c, FULL, 2.4)
    for k, (name, one, two, fill) in enumerate((("1: white", "imine and", "Amadori product", "#FFFFFF"), ("2: yellow", "small pieces,", "many smells", "#FDF3C4"),
                                                ("3: brown", "pieces join to", "large molecules", shade(2.6)))):
        a = 0.15 + 4.55 * k
        card(c, a, 1.45, a + 4.05, 4.65, fill=fill, color=INK)
        words(c, a + 2.0, 5.05, name)
        words(c, a + 2.0, 0.95, one)
        words(c, a + 2.0, 0.5, two)
        if k < 2:
            way(c, (a + 4.1, 3.05), (a + 4.5, 3.05))
    for x, y in ((0.95, 3.9), (2.6, 3.2), (1.0, 2.1)):
        hexagon(c, x, y, 0.26)
        coil(c, x + 0.85, y, 0.9, 4, 0.14)
        c.segment((x + 0.26, y), (x + 0.42, y), color=INK, width=1.0)
    seat = random.Random(4)
    for k in range(12):
        x, y, t = 5.2 + (k % 4) * 0.98 + seat.uniform(-0.12, 0.12), 2.0 + (k // 4) * 0.78 + seat.uniform(-0.1, 0.1), seat.uniform(0, math.pi)
        c.path([(x - 0.2 * math.cos(t), y - 0.2 * math.sin(t)), (x + 0.08 * math.sin(t), y - 0.08 * math.cos(t)), (x + 0.2 * math.cos(t), y + 0.2 * math.sin(t))], color=("#92400E", "#B45309", "#78716C")[k % 3], width=2.0)
    smell(c, 8.1, 4.8, 0.85, n=3, gap=0.3)
    for row in range(3):
        y = 2.05 + 0.95 * row
        c.path([(9.55 + 3.3 * t / 60, y + 0.2 * math.sin(0.42 * t + row) + 0.1 * math.sin(1.1 * t + 2 * row)) for t in range(61)], color=("#4E2A10", "#7A4519", "#4E2A10")[row], width=2.6)


@figure("e3-05-maillard-map", size=(FULL, 3.55), aspect="auto", kind="map",
        alt="A thick road from sugar and amino acid over the Amadori product and the dicarbonyls to the brown molecules. At the Amadori product the amine leaves "
            "and goes back to the start. From the dicarbonyls one road goes to furans, caramel, one to diacetyl, butter, and one meets an amino "
            "acid again: the Strecker reaction gives aldehydes, malt, potato, flowers, and pyrazines, nuts.")
def map_(c):
    """E3, Chapter 5, fig:mad-map."""
    page(c, FULL, 3.55)
    y = 4.5
    stations = ((1.15, 1.95, "sugar", "$+$ amino acid", "white"), (4.35, 1.95, "Amadori", "product", "white"), (7.75, 2.1, r"two C$=$O side", "by side", "#FDF3C4"), (12.0, 2.4, "brown", "molecules", shade(2.6)))
    for a, b in ((2.15, 3.35), (5.35, 6.65), (8.85, 10.75)):
        c.arrow((a, y), (b, y), color=BROWN, width=4.0)
    for x, w, one, two, fill in stations:
        card(c, x - w / 2, y - 0.6, x + w / 2, y + 0.6, fill=fill, color=INK)
        words(c, x, y + 0.23, one)
        words(c, x, y - 0.23, two)
    bent(c, (4.35, 5.15), (1.15, 5.15), -0.45, PROTEIN)
    words(c, 2.75, 6.45, "the amine is free again", color=PROTEIN)
    for x, one, two, color in ((6.6, "furans", "caramel", SUGAR), (9.0, "diacetyl", "butter", SUGAR)):
        way(c, (7.75 + (x - 7.75) * 0.3, 5.2), (x, 6.55), color)
        words(c, x, 7.0, one, color=color)
        words(c, x, 7.45, two)
        smell(c, x, 7.85, 0.65)
    words(c, 12.0, 7.2, "from the sugar", color=SUGAR)
    words(c, 12.0, 6.75, "only", color=SUGAR)
    card(c, 6.65, 2.0, 8.85, 2.85, fill=tint(RIGHT, 0.85), color=RIGHT)
    words(c, 7.75, 2.42, "Strecker")
    way(c, (7.75, 3.85), (7.75, 2.95), RIGHT)
    c.path([(1.15, 3.85), (1.15, 2.42), (6.4, 2.42)], color=PROTEIN, width=1.6, arrow="->")
    words(c, 3.8, 2.75, "an amino acid again", color=PROTEIN)
    way(c, (7.1, 1.9), (5.3, 1.3), RIGHT)
    way(c, (8.4, 1.9), (10.0, 1.3), RIGHT)
    words(c, 4.6, 0.9, "aldehydes", color=RIGHT)
    words(c, 4.6, 0.42, "malt, potato, flowers")
    words(c, 10.7, 0.9, "pyrazines", color=RIGHT)
    words(c, 10.7, 0.42, "nuts, roast")
    way(c, (9.0, 2.6), (11.4, 3.8), BROWN)


@figure("e3-05-brown-polymer-unknown", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left, a pyrrole ring, a furan ring, a pyridine ring and a row of double bonds. Right, a long wavy brown chain with coloured rings in no order and "
            "three question marks where they are joined.")
def polymer(c):
    """E3, Chapter 5, fig:mad-polymer."""
    page(c, FULL, 2.3)
    five = {1: (0.0, 0.85), 2: (0.81, 0.26), 3: (0.5, -0.69), 4: (-0.5, -0.69), 5: (-0.81, 0.26)}
    six = {k + 1: (math.sin(math.radians(60 * k)), math.cos(math.radians(60 * k))) for k in range(6)}
    draw(c, "[NH:1]1[CH:2]=[CH:3][CH:4]=[CH:5]1", five, 0.9, 4.3, colours={1: NITRO}, bond=0.62, h={1: "up"})
    draw(c, "[O:1]1[CH:2]=[CH:3][CH:4]=[CH:5]1", five, 2.7, 4.2, colours={1: WRONG}, bond=0.62)
    draw(c, "[n:1]1[cH:2][cH:3][cH:4][cH:5][cH:6]1", six, 4.6, 4.2, colours={1: NITRO}, bond=0.62)
    draw(c, "[CH3:1][CH:2]=[CH:3][CH:4]=[CH:5][CH:6]=[CH:7][CH3:8]", {k: (0.87 * k, -0.5 * (k % 2)) for k in range(1, 9)}, 2.75, 1.9, bond=0.62)
    for x, t in ((0.9, "pyrrole"), (2.7, "furan"), (4.6, "pyridine")):
        words(c, x, 3.2, t, color=PALE)
    words(c, 2.75, 1.05, "a row of double bonds", color=PALE)
    words(c, 2.75, 0.4, "parts that were found")
    c.segment((5.75, 0.4), (5.75, 5.3), color="#D1D5DB", width=0.9)
    line = [(6.4 + 6.6 * t / 120, 3.0 + 0.95 * math.sin(2 * math.pi * t / 60) + 0.25 * math.sin(2 * math.pi * t / 23)) for t in range(121)]
    c.path(line, color=BROWN, width=2.6)
    for n, color in ((6, NITRO), (24, SUGAR), (43, SUGAR), (66, NITRO), (83, WRONG), (112, SUGAR)):
        hexagon(c, *line[n], 0.26, color=color, fill=tint(color, 0.7))
    for n in (33, 74, 98):
        c.circle(line[n], 0.24, fill="white", color=GREY, width=0.9, layer=MARK)
        words(c, *line[n], "?")
    words(c, 9.7, 0.4, "the order and the links are not known")


@figure("e3-05-caramel-steps", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three fields from white over yellow brown to dark brown: sucrose, broken into glucose and fructose, and joined to large molecules. A drop of water "
            "rises at each arrow. Under the last field stand two formulas, C24H36O18 and C36H50O25.")
def caramel(c):
    """E3, Chapter 5, fig:mad-caramel-steps."""
    page(c, FULL, 2.3)
    for k, (one, two, fill) in enumerate((("sucrose", "two rings", "#FFFFFF"), ("rings open,", "small pieces fly off", shade(1.6)), ("large molecules", "", shade(3.6)))):
        a = 0.15 + 4.75 * k
        card(c, a, 1.75, a + 3.6, 4.35, fill=fill, color=INK)
        words(c, a + 1.8, 1.25, one)
        if two:
            words(c, a + 1.8, 0.78, two, color=PALE)
        if k < 2:
            way(c, (a + 3.7, 2.8), (a + 4.65, 2.8))
            drop(c, a + 4.17, 3.45, 0.17)
            way(c, (a + 4.17, 3.95), (a + 4.17, 4.75), WATER, 1.0)
            words(c, a + 4.17, 5.05, "water", color=WATER)
    for x, y in ((0.8, 3.6), (2.5, 3.7), (1.6, 2.4)):
        hexagon(c, x, y, 0.27)
        hexagon(c, x + 0.68, y, 0.27)
        c.segment((x + 0.27, y), (x + 0.41, y), color=SUGAR, width=1.4)
    for x, y, t in ((5.5, 3.7, 0.2), (6.6, 3.4, 1.2), (7.7, 3.8, 2.3), (5.6, 2.4, 2.8), (6.8, 2.3, 0.6), (7.8, 2.6, 1.6)):
        c.path([(x - 0.3 * math.cos(t), y - 0.3 * math.sin(t)), (x + 0.1 * math.sin(t), y - 0.1 * math.cos(t)), (x + 0.3 * math.cos(t), y + 0.3 * math.sin(t))], color=BROWN, width=2.0)
    for row in range(3):
        c.path([(9.95 + 2.95 * t / 60, 2.3 + 0.75 * row + 0.16 * math.sin(0.4 * t + row)) for t in range(61)], color="#3B1D08", width=2.6)
    words(c, 11.45, 0.78, r"C\textsubscript{24}H\textsubscript{36}O\textsubscript{18}, C\textsubscript{36}H\textsubscript{50}O\textsubscript{25}", color=PALE)


def tuber(c, x, y, fill, w=0.95, h=0.6):
    c.polygon([(x + w * math.cos(t) * (1 + 0.06 * math.sin(3 * t)), y + h * math.sin(t) * (1 + 0.05 * math.cos(2 * t))) for t in np.linspace(0, 2 * math.pi, 50)][:-1], fill=fill, color=INK, width=0.9)


@figure("e3-05-cold-store-makes-sugar", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two rows. Above, a store at 4 degrees Celsius: starch grains and many sugar hexagons in the potato, and a dark slice after the pan. Below, "
            "a store at 20 degrees: starch grains and one hexagon, and a light slice.")
def cold(c):
    """E3, Chapter 5, fig:mad-cold-store."""
    page(c, FULL, 2.6)
    for y, t, n, level, more in ((4.6, "4 °C", 9, 4.6, "more acrylamide"), (1.6, "20 °C", 1, 1.8, "less acrylamide")):
        color = WATER if n > 1 else SUGAR
        card(c, 0.2, y - 1.0, 2.3, y + 1.0, fill=tint(color, 0.9), color=color)
        words(c, 1.25, y, t, color=color)
        way(c, (2.45, y), (3.05, y))
        c.polygon([(5.3 + 2.0 * math.cos(u), y + 1.1 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 60)][:-1], fill="#FDF6E3", color=INK, width=1.0)
        for gx, gy in ((4.1, 0.25), (4.3, -0.45), (4.9, 0.6), (5.0, -0.2))[: 2 if n > 1 else 4] + (() if n > 1 else ((5.9, 0.3), (5.7, -0.55), (6.6, -0.1))):
            c.circle((gx, y + gy), 0.24, fill="white", color=GREY, width=1.0)
        for k in range(n):
            hexagon(c, 5.0 + 0.55 * (k % 4) if n > 1 else 6.4, y + 0.5 - 0.48 * (k // 4), 0.17)
        way(c, (7.5, y), (8.2, y))
        words(c, 7.85, y + 0.35, "pan", color=PALE)
        tuber(c, 9.4, y, shade(level))
        words(c, 10.6, y + 0.22, "dark" if n > 1 else "light", pos="right")
        words(c, 10.6, y - 0.22, more, pos="right")
    c.circle((4.0, 3.1), 0.17, fill="white", color=GREY, width=1.0)
    words(c, 4.3, 3.1, "starch", pos="right", color=PALE)
    hexagon(c, 5.9, 3.1, 0.17)
    words(c, 6.2, 3.1, "sugar", pos="right", color=PALE)


@figure("e3-05-ladder-of-evidence", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three rows. Cells and animals: it can change genes and cause tumours, at large doses. Studies with people: mostly no rise was seen, and a small one "
            "could hide. Comparing doses: the distance is too small to be free of concern.")
def ladder(c):
    """E3, Chapter 5, fig:mad-ladder."""
    page(c, FULL, 2.9)
    words(c, 4.0, 6.95, "what was seen", pos="right", color=PALE)
    words(c, 9.35, 6.95, "what it does not say", pos="right", color=PALE)
    for k, (name, more, a, b, color) in enumerate((("cells and", "animals", ("changes in genes, tumours", "after large doses"), ("how large the risk is", "from food"), ACID),
                                                   ("people", "", ("mostly no rise, and studies", "do not all agree"), ("that nothing is there:", "a small effect can hide"), COMPUTED),
                                                   ("comparing", "doses", ("the distance between the", "doses gives concern"), ("what one person", "should do"), SUGAR))):
        y = 5.55 - 2.15 * k
        card(c, 0.15, y - 0.85, W - 0.15, y + 0.85, fill=tint(color, 0.92), color=color)
        lines(c, 0.45, y + (0.23 if more else 0), [name, more] if more else [name], color=color)
        lines(c, 4.0, y + 0.23, a)
        lines(c, 9.35, y + 0.23, b)


@figure("e3-05-error-brown-is-coal", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Above, crossed out: a grey scale from white over grey to black, with the word brown under its middle. Below, ticked: a white field, then a brown "
            "field with C, H, O and N, and after it a black field with nearly only C.")
def coal(c):
    """E3, Chapter 5, fig:mad-error-coal."""
    page(c, FULL, 2.3)
    for k in range(40):
        g = round(255 - 5.6 * k)
        x = 1.6 + 0.27 * k
        c.polygon([(x, 4.0), (x + 0.28, 4.0), (x + 0.28, 5.1), (x, 5.1)], fill=f"#{g:02X}{g:02X}{g:02X}", color=None)
    c.polygon([(1.6, 4.0), (12.41, 4.0), (12.41, 5.1), (1.6, 5.1)], color=INK, width=0.8)
    cross(c, 0.75, 4.55, 0.25)
    words(c, 2.2, 3.6, "white")
    words(c, 7.0, 3.6, "brown is half of black", color=WRONG)
    words(c, 11.8, 3.6, "coal")
    hook(c, 0.75, 1.75, 0.28, RIGHT)
    for x, fill, one, two, ink in ((2.95, "#FFFFFF", "sugar, amine", "C, H, O, N", INK), (7.0, shade(3), "brown molecules", "C, H, O, N", INK), (11.05, "#343434", "coal", "nearly all C", "white")):
        card(c, x - 1.36, 1.15, x + 1.36, 2.35, fill=fill, color=INK)
        c.text((x, 1.98), r"\strut " + one, color=ink, gap=0)
        c.text((x, 1.52), r"\strut " + two, color=ink, gap=0)
    way(c, (4.45, 1.75), (5.5, 1.75))
    way(c, (8.5, 1.75), (9.55, 1.75))
    words(c, 4.97, 0.7, "new molecules", color=PALE)
    words(c, 9.02, 0.7, "another step, later", color=PALE)


@figure("e3-05-summary-browning", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="A road from sugar and amine over the imine and the Amadori product to smells and brown. Above it: ten degrees more, a dry surface and base make it "
            "faster. Below it: free asparagine takes another road to acrylamide.")
def summary(c):
    """E3, Chapter 5, fig:mad-summary."""
    page(c, FULL, 3.3)
    y = 4.4
    items = ((1.15, "sugar", "$+$ amine", "white"), (4.45, "imine", r"C$=$N", "white"), (7.75, "Amadori", r"C$=$O at 2", "white"))
    for x, one, two, fill in items:
        card(c, x - 1.0, y - 0.6, x + 1.0, y + 0.6, fill=fill, color=INK)
        words(c, x, y + 0.23, one)
        words(c, x, y - 0.23, two, color=PALE)
    c.arrow((2.3, y + 0.12), (3.3, y + 0.12), color=INK, width=1.2)
    c.arrow((3.3, y - 0.12), (2.3, y - 0.12), color=INK, width=1.2)
    drop(c, 2.8, y - 0.65, 0.15)
    c.arrow((5.55, y), (6.65, y), color=INK, width=1.2)
    way(c, (8.85, y + 0.15), (10.0, y + 0.85), RIGHT)
    way(c, (8.85, y - 0.15), (10.0, y - 0.85), BROWN)
    card(c, 10.15, y + 0.35, 13.25, y + 1.4, fill=tint(RIGHT, 0.88), color=RIGHT)
    words(c, 11.7, y + 0.87, "smells")
    card(c, 10.15, y - 1.4, 13.25, y - 0.35, fill=shade(2.8), color=INK)
    words(c, 11.7, y - 0.87, "brown")
    words(c, 0.15, 7.6, "faster:", pos="right")
    for x, t, color in ((3.0, "10 °C more", WRONG), (5.9, "a dry surface", SUGAR), (8.8, "less acid", NITRO)):
        card(c, x - 1.25, 7.25, x + 1.25, 7.95, fill=tint(color, 0.9), color=color)
        words(c, x, 7.6, t, color=color)
        way(c, (x, 7.15), (x, 6.55), color, 1.1)
    c.segment((1.75, 6.4), (9.6, 6.4), color=GREY, width=1.0)
    c.path([(1.15, 3.7), (1.15, 1.4), (6.35, 1.4)], color=ACID, width=1.6, arrow="->")
    words(c, 3.8, 1.78, "with free asparagine", color=ACID)
    words(c, 3.8, 1.0, "hot and dry", color=PALE)
    card(c, 6.5, 0.95, 9.2, 1.85, fill=tint(ACID, 0.9), color=ACID)
    words(c, 7.85, 1.4, "acrylamide", color=ACID)
    words(c, 9.45, 1.62, "tumours in animals,", pos="right")
    words(c, 9.45, 1.18, "people: not settled", pos="right")
