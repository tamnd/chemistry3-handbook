"""E4, Chapter 3: exchanges that keep the sum of the charges, and plagioclase. The radii are those of data/E4/ion-radii/extract/radii.csv."""

from _e4_gst import (
    FILL,
    FULL,
    GREY,
    INK,
    ION,
    MOLAR,
    PALE,
    PLAGIOCLASE,
    Plot,
    ball,
    bold,
    card,
    figure,
    np,
    page,
    radii,
    sign,
    tint,
    way,
    words,
)

COLOURS = "real"


@figure("e4-03-two-for-two", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Two cards with an arrow between them. Left, sodium 1+ with 118 pm and silicon 4+ with 26 pm leave, together 5 charges. Right, calcium 2+ with 112 pm and aluminium 3+ with 39 pm come, together 5 charges.")
def two_for_two(c):
    """E4, Chapter 3, fig:gst-two-for-two."""
    page(c, FULL, 2.2)
    eight, four = radii(8), radii(4)
    s = 100.0
    for x0, head, hole, corner in ((0.1, "these two leave", ("Na", 1), ("Si", 4)), (7.36, "these two come", ("Ca", 2), ("Al", 3))):
        card(c, x0, 0.2, x0 + 6.0, 5.4, color=PALE)
        bold(c, x0 + 3.0, 5.0, head)
        for x, ion, size, where in ((x0 + 1.75, hole, eight, "hole, 8 neighbours"), (x0 + 4.5, corner, four, "tetrahedron, 4")):
            r = size[ion] / s
            ball(c, x, 3.05, r, ION[ion[0]], sign(*ion) if r > 0.5 else "", k=0.6)
            if r <= 0.5:
                words(c, x, 3.75, sign(*ion))
            words(c, x, 1.55, f"{size[ion]:g} pm")
            words(c, x, 1.1, where, color=GREY)
        words(c, x0 + 3.0, 0.55, f"charges: {hole[1]} + {corner[1]} = {hole[1] + corner[1]}")
        assert hole[1] + corner[1] == 5
    way(c, (6.25, 3.05), (7.22, 3.05), width=2.0)


def oxides(an):
    """Percent by mass of the oxides in Na(1-x)Ca(x)Al(1+x)Si(3-x)O8."""
    x = np.asarray(an, float) / 100
    mass = {"SiO2": (3 - x) * MOLAR["SiO2"][0], "Al2O3": (1 + x) / 2 * MOLAR["Al2O3"][0], "CaO": x * MOLAR["CaO"][0], "Na2O": (1 - x) / 2 * MOLAR["Na2O"][0]}
    total = sum(mass.values())
    return {k: 100 * m / total for k, m in mass.items()}


@figure("e4-03-plagioclase-in-steps", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Four lines against An from 0 to 100. Silicon dioxide falls from 69 to 43 percent, aluminium oxide rises from 19 to 37, calcium oxide rises from 0 to 20, and sodium oxide falls from 12 to 0. An upright line at An 38 meets them at 58.7, 26.2, 7.9 and 7.2.")
def plagioclase_in_steps(c):
    """E4, Chapter 3, fig:gst-steps-of-plagioclase."""
    page(c, FULL, 3.0)
    p = Plot(c, (1.35, 1.15, 11.6, 6.75), (0, 100), (0, 72))
    for y in range(20, 61, 20):
        p.level(y, color=PALE, width=0.6, dash="solid")
    p.axes(range(0, 101, 20), range(0, 61, 20), "An", "percent by mass")
    an = np.linspace(0, 100, 101)
    lines = oxides(an)
    names = {"SiO2": "SiO$_2$", "Al2O3": "Al$_2$O$_3$", "CaO": "CaO", "Na2O": "Na$_2$O"}
    at = oxides(38)
    assert [round(float(at[k]), 1) for k in names] == [58.7, 26.2, 7.9, 7.2]
    p.upright(38, y1=66)
    p.text(38, 69.5, "An 38", color=GREY)
    for (k, name), color, dy in zip(names.items(), (ION["Si"], ION["Al"], ION["Ca"], ION["Na"]), (4, 4, 3.6, -3.4), strict=True):
        p.points(an, lines[k], color=color, width=1.8)
        p.text(101.5, float(lines[k][-1]), name, pos="right", color=color)
        p.squares([38], [float(at[k])], color=color)
        p.text(39.5, float(at[k]) + dy, f"{float(at[k]):.1f}", pos="right", color=color)


@figure("e4-03-zoned-crystal", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A plagioclase crystal with six rings, one inside the other. The numbers from the middle to the rim are An 72, 66, 58, 63, 47 and 35. Beside it an arrow from the middle to the rim says that the inner part grew first.")
def zoned(c):
    """E4, Chapter 3, fig:gst-zoned."""
    page(c, FULL, 2.7)
    rings = (72, 66, 58, 63, 47, 35)
    x, y = 4.7, 3.42
    for k in range(len(rings) - 1, -1, -1):
        a, b, cut = 0.95 + 0.73 * k, 0.55 + 0.52 * k, 0.35 + 0.1 * k
        q = [(x - a + cut, y - b), (x + a, y - b), (x + a, y + b - cut), (x + a - cut, y + b), (x - a, y + b), (x - a, y - b + cut)]
        c.polygon(q, fill=tint(PLAGIOCLASE, 1.05 - rings[k] / 85), color=INK, width=0.8, layer=FILL)
        words(c, x + (a - 0.36 if k else 0), y, str(rings[k]))
    way(c, (10.1, 3.42), (13.1, 3.42), width=1.6)
    words(c, 10.1, 3.9, "middle", pos="right")
    words(c, 13.1, 3.9, "rim", pos="left")
    words(c, 10.1, 2.95, "first", pos="right", color=GREY)
    words(c, 13.1, 2.95, "last", pos="left", color=GREY)
    words(c, 11.6, 5.2, "the numbers are An,")
    words(c, 11.6, 4.75, "and they are invented")
    words(c, 11.6, 1.5, "darker: more calcium", color=GREY)


@figure("e4-03-check-balance-the-charge", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table of four exchanges. A: two magnesium 2+ leave, one sodium 1+ and one aluminium 3+ come. B: one silicon 4+ leaves, one aluminium 3+ comes. C: three iron 2+ leave, two iron 3+ and an empty seat come. D: one potassium 1+ leaves, one strontium 2+ comes.")
def balance(c):
    """E4, Chapter 3, fig:gst-balance."""
    page(c, FULL, 1.75)
    rows = (("A", ("2 " + sign("Mg", 2)), sign("Na", 1) + " + " + sign("Al", 3)), ("B", sign("Si", 4), sign("Al", 3)),
            ("C", "3 " + sign("Fe", 2), "2 " + sign("Fe", 3) + " + an empty seat"), ("D", sign("K", 1), sign("Sr", 2)))
    words(c, 3.0, 4.0, "leaves", pos="right", color=GREY)
    words(c, 7.6, 4.0, "comes", pos="right", color=GREY)
    c.segment((0.6, 3.65), (12.9, 3.65), color=INK, width=0.9)
    for k, (name, out, into) in enumerate(rows):
        y = 3.15 - 0.78 * k
        bold(c, 1.0, y, name)
        words(c, 3.0, y, out, pos="right")
        way(c, (5.5, y), (6.9, y), color=GREY)
        words(c, 7.6, y, into, pos="right")
        c.segment((0.6, y - 0.39), (12.9, y - 0.39), color=PALE if k < 3 else INK, width=0.6 if k < 3 else 0.9)
