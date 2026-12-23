"""I1, Chapter 4, Section 5: the streams of hydrogen, methane with steam, four colour names, and energy by mass and by volume."""

from _i1_04 import COLOUR, DOWN, FULL, HYDRO, MARK, PULL, STRUT, bond, el, math, np, page, tint, words

from chb.figlib import figure

ALL = 94.0                                                         # million tonnes in 2021 (wikipediahydrogeneconomy2026)
SIDE = ALL / 6
MADE = ALL - SIDE
GAS, COAL = 0.70 * MADE, 0.30 * MADE                               # the clean road is less than 1 percent and part of neither
assert round(SIDE) == 16 and round(MADE) == 78 and round(GAS) == 55 and round(COAL) == 23


def stream(c, x0, x1, a, b, wide, colour):
    """A band of the same width from (x0, middle a) to (x1, middle b)."""
    t = np.linspace(0, 1, 60)
    y = a + (b - a) * (3 * t ** 2 - 2 * t ** 3)
    x = x0 + (x1 - x0) * t
    c.polygon([*((u, v + wide / 2) for u, v in zip(x, y, strict=True)), *((u, v - wide / 2) for u, v in reversed(list(zip(x, y, strict=True))))],
              fill=colour, color=None)


@figure("i1-04-hydrogen-family-tree", size=(FULL, 2.75), kind="drawing",
        alt="Four streams run from left to right into one bar of 94 million tonnes. Natural gas about 55, coal about 23, and side product of other "
            "processes about 16. A thin line for hydrogen that is made on purpose with little carbon dioxide has less than 1.")
def family_tree(c):
    page(c, FULL, 2.75)
    k, x0, x1 = 0.044, 4.1, 9.6
    top = 5.75
    y = top
    for name, note, mass, start, colour in (("natural gas", "methane with steam", GAS, 5.35, tint(PULL, 0.45)), ("coal", "with steam and oxygen", COAL, 3.1, "#8C9096"),
                                            ("side product", "of other processes", SIDE, 1.55, tint(DOWN, 0.55))):
        w = k * mass
        stream(c, x0, x1, start, y - w / 2, w, colour)
        c.text((x0 - 0.2, start + 0.22), STRUT + name, pos="left", gap=0)
        c.text((x0 - 0.2, start - 0.24), STRUT + note, pos="left", gap=0, size="footnotesize", color="muted")
        c.text((x0 + 0.25, start), STRUT + f"about {mass:.0f}", pos="right", gap=0, size="footnotesize")
        y -= w
    stream(c, x0, x1, 0.45, y - 0.015, 0.03, MARK)
    c.text((x0 - 0.2, 0.45), STRUT + "low in carbon: under 1", pos="left", gap=0, size="footnotesize", color=MARK)
    c.polygon([(x1, y), (x1 + 0.5, y), (x1 + 0.5, top), (x1, top)], fill=HYDRO, width=0.9)
    m = (y + top) / 2
    c.text((x1 + 0.75, m + 0.5), "94", pos="right", gap=0, size="Large")
    words(c, x1 + 0.75, m, ("million tonnes", "of hydrogen", "in 2021"))
    c.text((x1 + 0.3, 6.45), "numbers in million tonnes", pos="center", size="footnotesize", color="muted")


OLD, NEW = tint(DOWN, 0.55), "#FFFFFF"


def hydrogen(c, x, y, old, r=0.27):
    c.circle((x, y), r, n=40, fill=OLD if old else NEW, color="ink", width=0.9)
    c.label((x, y), r"\mathrm{H}", pos="center", size="footnotesize", tick=True)


def water(c, x, y, k=0.68):
    ends = [(x + k * math.cos(math.radians(a)), y + k * math.sin(math.radians(a))) for a in (-90 - 52.2, -90 + 52.2)]
    for p in ends:
        bond(c, (x, y), p, width=2)
        hydrogen(c, *p, False)
    el.atom(c, (x, y), "O", r=0.36)


@figure("i1-04-steam-and-methane", size=(FULL, 2.0), kind="particles",
        alt="Left: one molecule of methane with four shaded hydrogens and two molecules of water with four white hydrogens. Right: one molecule "
            "of carbon dioxide and four molecules of hydrogen. Four of the eight atoms in them are shaded and four are white.")
def steam_and_methane(c):
    page(c, FULL, 2.0)
    x, y = 1.35, 3.0
    for a in (60, 165, 235, 315):
        p = (x + 0.88 * math.cos(math.radians(a)), y + 0.88 * math.sin(math.radians(a)))
        bond(c, (x, y), p, width=2)
        hydrogen(c, *p, True)
    el.atom(c, (x, y), "C", r=0.4)
    c.text((2.7, 3.0), "+")
    water(c, 3.75, 3.25)
    water(c, 5.55, 3.25)
    c.arrow((6.45, 3.0), (7.25, 3.0), width=1.8)
    x = 8.75
    for d in (-0.88, 0.88):
        for s in (-0.07, 0.07):
            bond(c, (x, y + s), (x + d, y + s), width=1.5)
        el.atom(c, (x + d, y), "O", r=0.36)
    el.atom(c, (x, y), "C", r=0.4)
    c.text((10.4, 3.0), "+")
    for i in range(4):
        u, v = 11.15 + 1.35 * (i % 2), 3.55 - 1.1 * (i // 2)
        bond(c, (u, v), (u + 0.62, v), width=2)
        hydrogen(c, u, v, i < 2)
        hydrogen(c, u + 0.62, v, i < 2)
    for x, s in ((1.35, r"\mathrm{CH_4}"), (4.75, r"\mathrm{2\,H_2O}"), (8.75, r"\mathrm{CO_2}"), (12.15, r"\mathrm{4\,H_2}")):
        c.label((x, 1.35), s, pos="center")
    for x, old, w in ((2.6, True, "four H from the methane"), (7.6, False, "four H from the water")):
        hydrogen(c, x, 0.5, old, r=0.24)
        c.text((x + 0.4, 0.5), STRUT + w, pos="right", gap=0, size="footnotesize")


@figure("i1-04-colours-of-hydrogen", size=(FULL, 2.7), kind="drawing",
        alt="A table with four rows. Grey: from methane, the carbon dioxide goes out. How much for each kilogram? Blue: from methane, the carbon "
            "dioxide is caught. How much is caught, and how much methane was lost? Green: from water, with electricity from wind, sun or rivers. "
            "Is the electricity extra? White: made by the Earth. How much is there, and what does the well cost?")
def colours(c):
    page(c, FULL, 2.7)
    rows = (("grey", "#8C9096", "white", ("from methane,", "the carbon dioxide goes out"), ("How many kilograms of it", "for one of hydrogen?")),
            ("blue", "#2F6FA8", "white", ("from methane,", "the carbon dioxide is caught"), ("How much is caught? How much", "methane was lost before?")),
            ("green", "#3E8A3A", "white", ("from water, with electricity", "from wind, sun or rivers"), ("Is this electricity extra, or", "is it missing somewhere else?")),
            ("white", "#FFFFFF", "ink", ("the Earth made it", "without a plant"), ("How much is there, and", "for how many years?")))
    for x, w in ((2.35, "what the name claims"), (7.95, "what you ask")):
        c.text((x, 6.45), STRUT + w, pos="right", gap=0, color="muted")
    for i, (name, fill, ink, claim, ask) in enumerate(rows):
        y = 5.4 - 1.5 * i
        c.segment((0.15, y + 0.75), (13.3, y + 0.75), color="light", width=0.9)
        c.rounded_rect(0.15, y - 0.5, 1.95, y + 0.5, 0.13, fill=fill, color="ink", width=0.9)
        c.text((1.05, y), STRUT + name, color=ink)
        words(c, 2.35, y + 0.22, claim, lead=0.45)
        words(c, 7.95, y + 0.22, ask, lead=0.45)


@figure("i1-04-by-mass-by-volume", size=(FULL, 2.2), kind="graph",
        alt="Two groups of bars. In one kilogram: hydrogen 142 MJ, petrol 46.4, a lithium-ion battery 0.875. In one litre: pressed hydrogen 5.3 MJ, "
            "petrol 34.2, the battery 2.63.")
def by_mass(c):
    page(c, FULL, 2.2)
    data = (("in one kilogram (MJ)", 0.1, 4.2 / 142, ((142, "142"), (46.4, "46.4"), (0.875, "0.875"))),
            ("in one litre (MJ)", 7.75, 4.2 / 34.2, ((5.3, "5.3"), (34.2, "34.2"), (2.63, "2.63"))))
    names = ("hydrogen", "petrol", "battery")
    for title, x0, k, bars in data:
        left = x0 + (1.75 if x0 < 1 else 0)
        c.text((left, 4.95), STRUT + title, pos="right", gap=0)
        for i, (v, s) in enumerate(bars):
            y = 3.85 - 1.3 * i
            c.polygon([(left, y - 0.42), (left + k * v, y - 0.42), (left + k * v, y + 0.42), (left, y + 0.42)], fill=(HYDRO, tint(COLOUR["C"], 0.5), tint(PULL, 0.4))[i],
                      width=0.9)
            c.label((left + k * v, y), s, pos="right", gap=4)
            if x0 < 1:
                c.text((left - 0.2, y), STRUT + names[i], pos="left", gap=0)
        c.segment((left, 0.6), (left, 4.5), width=1.2)
