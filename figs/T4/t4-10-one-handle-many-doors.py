"""T4, Chapter 10, fig:ole-one-handle-many-doors. A room with ethene, four large doors with their doorkeepers, and a small door on the left."""

from _t4_10 import CHLOR, FULL, GOOD, GREY, METAL, NEW, OXY, arrow, f, figure, page, small, tint, words

H = 3.55
ROWS = [(OXY, "oxygen", [("silver", "ethylene oxide"), ("palladium", "ethanal")]), (CHLOR, "chlorine", [("a metal salt", "vinyl chloride")]),
        (NEW, [f("CO") + " and " + f("H2")], [("rhodium, cobalt", "one more carbon")]), (METAL, "ethene", [("a radical, a metal", "polyethylene")])]


@figure("t4-10-one-handle-many-doors", size=(FULL, H), kind="drawing",
        alt="A room full of ethene with four large doors on the right. The door of oxygen has two keepers: silver leads to ethylene oxide, palladium to "
            "ethanal. Chlorine leads to vinyl chloride, carbon monoxide with hydrogen to a chain with one more carbon atom, more ethene to polyethylene. A "
            "small door on the left leads to ethanol and ethylbenzene.")
def views(c):
    page(c, FULL, H)
    c.polygon([(2.55, 0.5), (4.35, 0.5), (4.35, 8.0), (2.55, 8.0)], fill=tint(GOOD, 0.9), color="ink", width=1.6)
    for x, y, t in ((3.1, 7.2, 20), (3.75, 6.2, -30), (3.0, 5.3, 60), (3.6, 4.6, 10), (3.05, 2.6, -20), (3.7, 1.8, 40), (3.15, 1.05, 0)):
        small(c, x, y, "ethene", 0.13, t)
    words(c, 3.4, 3.7, "ethene", colour=GOOD)
    words(c, 5.6, 8.45, "partner")
    words(c, 8.3, 8.45, "doorkeeper")
    words(c, 11.8, 8.45, "product")
    for k, (ink, partner, ways) in enumerate(ROWS):
        y = 7.05 - 1.85 * k
        c.polygon([(4.25, y - 0.7), (4.45, y - 0.7), (4.45, y + 0.7), (4.25, y + 0.7)], fill="#ffffff", color="#ffffff", width=0.5)
        c.polygon([(4.35, y + 0.7), (4.95, y + 0.9), (4.95, y - 0.5), (4.35, y - 0.7)], fill=tint(ink, 0.6), color="ink", width=1.1)
        c.circle((4.82, y + 0.15), 0.05, n=16, fill="ink", color="ink", width=0.5)
        words(c, 5.12, y + (0.0 if k != 2 else 0.0), partner, pos="right", colour=ink)
        for j, (keeper, product) in enumerate(ways):
            yy = y + (0 if len(ways) == 1 else 0.4 - 0.8 * j)
            c.rounded_rect(6.9, yy - 0.3, 9.75, yy + 0.3, 0.12, fill=tint(ink, 0.88), color=ink, width=1.0)
            words(c, 8.32, yy, keeper)
            arrow(c, [(9.85, yy), (10.35, yy)], colour=ink, width=1.4)
            words(c, 10.42, yy, product, pos="right")
    y = 4.35
    c.polygon([(2.45, y - 0.42), (2.65, y - 0.42), (2.65, y + 0.42), (2.45, y + 0.42)], fill="#ffffff", color="#ffffff", width=0.5)
    c.polygon([(2.55, y + 0.42), (2.15, y + 0.54), (2.15, y - 0.3), (2.55, y - 0.42)], fill=tint(GREY, 0.7), color="ink", width=1.0)
    words(c, 1.05, 5.9, ["water:", "ethanol"])
    words(c, 1.05, 2.9, ["benzene:", "ethylbenzene"])
    arrow(c, [(2.05, 4.6), (1.3, 5.3)], colour=GREY)
    arrow(c, [(2.05, 4.1), (1.3, 3.5)], colour=GREY)
