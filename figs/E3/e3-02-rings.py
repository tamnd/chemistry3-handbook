"""E3, Chapter 2: the sugars as flat rings. Four small sugars, sucrose that takes water, a link to find, and the links of starch and of cellulose."""

from _e3_02 import (
    DOWN,
    FULL,
    GREY,
    INK,
    SUGAR,
    UP,
    WATER,
    Flat,
    bridge,
    card,
    figure,
    head,
    np,
    page,
    pair,
    words,
)


@figure("e3-02-four-small-sugars", size=(FULL, 3.3), kind="structure",
        alt="Four sugars as flat rings. Top left glucose, a ring of six corners with one oxygen atom in it. Bottom left fructose, a ring of five corners. Top right sucrose, "
            "a glucose ring and a fructose ring with an oxygen atom between them. Bottom right lactose, two rings of six with an oxygen atom between them.")
def four(c):
    page(c, FULL, 3.3)
    card(c, 0.1, 0.1, 4.75, 8.25, "light")
    card(c, 5.05, 0.1, 13.35, 8.25, "light")
    head(c, 2.45, 7.75, "one ring", SUGAR)
    head(c, 9.2, 7.75, "two rings", SUGAR)
    Flat(c, 2.35, 5.85, "glc", "b", 0.8)
    words(c, 2.4, 4.5, "glucose")
    Flat(c, 2.35, 2.25, "frf", "b", 0.8)
    words(c, 2.4, 0.75, "fructose")
    pair(c, 7.3, 5.95, "sucrose", 0.8, ink=DOWN)
    words(c, 8.9, 4.4, "sucrose = glucose + fructose")
    pair(c, 7.3, 2.25, "lactose", 0.8, ink=UP)
    words(c, 8.9, 0.75, "lactose = galactose + glucose")


@figure("e3-02-sucrose-splits", size=(FULL, 1.9), kind="structure",
        alt="Left, sucrose, a glucose ring and a fructose ring with an ochre oxygen atom between them, and a molecule of water in blue. An arrow to the right. "
            "Right, a glucose ring with an ochre OH group and a fructose ring with a blue OH group. Under the drawing the masses 342.3 and 18.0 on the left and 180.2 and 180.2 on the right.")
def splits(c):
    page(c, FULL, 1.9)
    y = 2.95
    pair(c, 1.35, y, "sucrose", 0.72, gap=1.05, ink=DOWN)
    words(c, 6.35, y + 0.95, r"$\mathrm{H_2O}$", color=WATER)
    words(c, 5.35, y + 0.95, "+", color=GREY)
    c.arrow((5.85, y + 0.2), (6.85, y + 0.2), color=INK, width=1.6)
    Flat(c, 8.35, y, "glc", "a", 0.72, colours={(1, "down"): DOWN})
    Flat(c, 11.6, y, "frf", "b", 0.72, view="aside", colours={(2, "up"): WATER})
    for x, a, b in ((2.65, "sucrose", "342.3 g/mol"), (6.35, "water", "18.0 g/mol"), (8.6, "glucose", "180.2 g/mol"), (11.6, "fructose", "180.2 g/mol")):
        words(c, x, 1.05, a, color=WATER if a == "water" else INK)
        words(c, x, 0.5, b, color=GREY)


@figure("e3-02-check-which-sugar", size=(FULL, 1.5), kind="structure",
        alt="A molecule of lactose as two flat rings. Four bonds have the letters A to D: A is the bond from carbon 4 of the left ring to its OH group, B a bond between two carbon atoms of the "
            "left ring, C the bond from the left ring to the oxygen atom between the rings, D the bond from the right ring to its oxygen atom.")
def which(c):
    page(c, FULL, 1.5)
    a, b, o = pair(c, 4.9, 1.8, "lactose", 1.0, gap=1.2)
    for letter, p, q, d in (("A", a[4], a.tip[4, "up"], (-0.36, -0.12)), ("B", a[2], a[3], (0.0, -0.36)), ("C", a[1], o, (-0.14, 0.38)), ("D", b[5], b["O"], (0.0, 0.33))):
        m = (np.asarray(p) + np.asarray(q)) / 2 + d
        c.circle(m, 0.22, fill="white", color=SUGAR, width=1.0)
        c.text(m, letter, color=SUGAR)


@figure("e3-02-two-links-two-shapes", size=(FULL, 2.9), kind="structure",
        alt="Above, three flat rings of glucose in a row, and each link goes down from the ring: starch. All three rings have the CH2OH group on top. Below, three rings, and each link goes up from carbon 1. "
            "The ring in the middle is turned over, so its CH2OH group points down: cellulose.")
def two_links(c):
    page(c, FULL, 2.9)
    size, step = 0.72, 3.15
    for y, name, form, ink, views in ((5.45, "starch", "a", DOWN, ("", "", "")), (1.65, "cellulose", "b", UP, ("", "over", ""))):
        way = "down" if form == "a" else "up"
        rings = []
        for k, v in enumerate(views):
            rings.append(Flat(c, 3.6 + step * k, y, "glc", form, size, v, leave=((1, way), (4, "down")), letters=True))
        for k in range(2):
            p, q = rings[k][1], rings[k + 1][4]
            up = form == "b" and k == 0
            bridge(c, p, q, y + (0.42 if up else -0.42), ink)
        for x, p, s in ((3.6 - 1.55, rings[0][4], -1), (3.6 + 2 * step + 1.55, rings[2][1], 1)):
            h = y - 0.42 if form == "a" or s < 0 else y + 0.42
            c.path([p, (p[0] + 0.3 * s, h), (x, h)], color=ink, width=1.4)
        head(c, 0.25, y + 1.4, name, ink, "right")
        words(c, 13.25, y + 1.4, r"each link down ($\alpha$)" if form == "a" else r"each link up ($\beta$), every second ring turned over", "left", ink)
    c.segment((0.2, 3.62), (13.2, 3.62), color="light", width=0.8)
