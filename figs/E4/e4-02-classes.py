"""E4, Chapter 2: the figures of the section on the four classes."""

from _e4_01 import (
    AIR,
    BACK,
    FILL,
    IRON,
    MELT,
    PALE,
    ROCK,
    SULFUR,
    arrow,
    left,
    page,
    rect,
    says,
    tint,
    words,
)
from _e4_02 import CLASS_OF, HUE, WORD, element, hatch, pot
from chb.figlib import FULL, figure

FLOORS = (("gas", AIR), ("melted stone", ROCK), ("melted sulfide", SULFUR), ("melted iron", IRON))


@figure("e4-02-four-layers-in-a-furnace", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A cut pot with four layers, from above: gas, melted stone, melted sulfide, melted iron. Double arrows go between neighbours. Beside it: 1, bonds choose the layer; 2, density orders the layers.")
def furnace(c):
    """E4, Chapter 2, fig:gds-furnace."""
    page(c, FULL, 2.6)
    tops = [(4.95 - 1.25 * i, 6.2 - 1.25 * i) for i in range(4)]
    pot(c, 0.4, 7.0, [(a, b, colour) for (a, b), (_, colour) in zip(tops, FLOORS, strict=True)])
    for (a, b), (name, _) in zip(tops, FLOORS, strict=True):
        left(c, 0.75, (a + b) / 2, name)
    for k in range(3):
        y = tops[k][0]
        for x in (4.3, 5.9):
            arrow(c, (x, y + 0.4), (x, y - 0.4), width=1.5)
            arrow(c, (x + 0.35, y - 0.4), (x + 0.35, y + 0.4), width=1.5)
    left(c, 7.9, 5.1, ["1. bonds choose", "the layer"], line=0.48)
    left(c, 7.9, 2.9, ["2. density orders", "the layers"], line=0.48)
    says(c, 13.35, 0.45, "drawn: nobody builds this furnace")


ROWS = (
    "H - - - - - - - - - - - - - - - - He",
    "Li Be - - - - - - - - - - B C N O F Ne",
    "Na Mg - - - - - - - - - - Al Si P S Cl Ar",
    "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr",
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe",
    "Cs Ba - Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn",
    "Fr Ra - - - - - - - - - - - - - - - -",
)
BELOW = ("La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu", "Ac Th Pa U Np Pu")


@figure("e4-02-table-in-four-colours", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="The periodic table in four colours with letters. Left and up to the middle R for rock, green. In the middle, lower half, I for iron, violet. Right of it S for sulfur, yellow, from copper and zinc to lead and bismuth. Far right A for air, blue, with hydrogen, carbon and nitrogen. Chromium, manganese, vanadium, niobium, molybdenum, tungsten, silver and germanium are hatched and have two letters.")
def table(c):
    """E4, Chapter 2, fig:gds-table."""
    page(c, FULL, 3.6)
    step, high, x0, y0, seen = 0.742, 0.79, 0.44, 8.7, set()
    for i, line in enumerate(ROWS):
        for j, e in enumerate(line.split()):
            if e != "-":
                element(c, x0 + j * step, y0 - i * high, e, h=0.375)
                seen.add(e)
    for i, line in enumerate(BELOW):
        for j, e in enumerate(line.split()):
            element(c, x0 + (j + 2) * step, y0 - (7.25 + i) * high, e, h=0.375)
            seen.add(e)
    assert set(CLASS_OF) <= seen
    for i in (5, 6):                                   # where the two rows below belong
        words(c, x0 + 2 * step, y0 - i * high, "*" * (i - 4))
        words(c, x0 + 1.2 * step, y0 - (i + 2.25) * high, "*" * (i - 4))
    for k, x in (("R", 0.2), ("I", 1.8), ("S", 3.5), ("A", 5.85)):
        rect(c, x, 0.87, x + 0.42, 1.29, colour=HUE[k], width=0.9, fill=tint(HUE[k], 0.72), layer=FILL)
        words(c, x + 0.21, 1.08, k)
        left(c, x + 0.55, 1.08, WORD[k])
    rect(c, 8.2, 0.87, 8.62, 1.29, colour=ROCK, width=0.9, fill=tint(ROCK, 0.72), layer=FILL)
    hatch(c, 8.2, 0.87, 8.62, 1.29, tint(IRON, 0.6))
    left(c, 8.75, 1.08, "the lists do not agree")
    rect(c, 0.2, 0.2, 0.62, 0.62, colour="#B9BEC6", width=0.9, fill="#EEF0F2", layer=FILL)
    left(c, 0.75, 0.4, "only traces, or made by people", colour="mutedtext")
    says(c, 13.35, 0.4, "drawn after an encyclopedia")


@figure("e4-02-with-two-hearts", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table of iron, oxygen, carbon and phosphorus against metal, sulfide, stone and air. Iron: core, sulfides, oxides in rocks. Oxygen: half of the crust, a fifth of the air. Carbon: melted iron, limestone and diamond, air. Phosphorus: phosphide in iron meteorites, phosphate.")
def two_hearts(c):
    """E4, Chapter 2, fig:gds-two-hearts."""
    page(c, FULL, 2.55)
    columns = ((3.4, "metal", IRON), (6.25, "sulfide", SULFUR), (9.1, "stone", ROCK), (12.0, "air", AIR))
    for x, t, colour in columns:
        rect(c, x - 1.38, 0.82, x + 1.38, 6.25, colour=None, width=0, fill=tint(colour, 0.88), layer=BACK)
        words(c, x, 5.9, t, colour=colour)
    cells = {"iron": ("core", "sulfides", "oxides in rocks", ""), "oxygen": ("", "", "half of the crust", "a fifth of the air"),
             "carbon": ("melted iron", "", "limestone, diamond", "air"), "phosphorus": (["in iron", "meteorites"], "", "phosphate", "")}
    for i, (name, row) in enumerate(cells.items()):
        y = 5.0 - 1.17 * i
        c.segment((0.1, y + 0.55), (13.38, y + 0.55), color=PALE, width=0.8)
        left(c, 0.1, y, name)
        for (x, _, colour), t in zip(columns, row, strict=True):
            if t:
                two = isinstance(t, list)
                c.circle((x, y + 0.27), 0.12, fill=colour, color=colour, width=0.6, layer=FILL)
                words(c, x, y - (0.32 if two else 0.17), t, line=0.38)
    says(c, 13.35, 0.45, "our choice of cases")


@figure("e4-02-check-colour-the-element", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Five empty boxes with a question mark and their neighbours. Rubidium between potassium, strontium and caesium, all R. Iridium between rhodium, osmium and platinum, all I. Cadmium between zinc, mercury and indium, all S, and silver with two letters. Krypton between argon and xenon, both A, and bromine, R. Iodine between bromine, R, tellurium, S, and xenon, A.")
def check_colour(c):
    """E4, Chapter 2, fig:gds-check-colour."""
    page(c, FULL, 2.05)
    w, h = 0.41, 0.5
    crosses = (("Rb", "K", "", "Sr", "Cs"), ("Ir", "Rh", "Os", "Pt", ""), ("Cd", "Zn", "Ag", "In", "Hg"), ("Kr", "Ar", "Br", "", "Xe"), ("I", "Br", "Te", "Xe", ""))
    for x, (e, up, west, east, down) in zip((0.95, 3.6, 6.4, 9.15, 12.05), crosses, strict=True):
        y = 2.95
        for name, dx, dy in ((up, 0, 1), (west, -1, 0), (east, 1, 0), (down, 0, -1)):
            if name:
                element(c, x + 2 * w * dx, y + 2 * h * dy, name, w, h)
        rect(c, x - w, y - h, x + w, y + h, colour="ink", width=1.6, fill="#ffffff", layer=FILL)
        words(c, x, y + 0.2, e)
        words(c, x, y - 0.21, "?", colour=MELT)
    left(c, 0.1, 4.8, "R rock, I iron, S sulfur, A air", colour="mutedtext")
    says(c, 13.35, 0.45, "drawn")


