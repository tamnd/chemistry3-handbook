"""M3, Chapter 14, fig:las-check-repair. Three invented things that are broken today, as cards."""

from _m3_14 import FULL, METAL, PULL, SCRAP, card, figure, page, says, tint, words

THINGS = (("kettle", ("5 MJ", "4 years", "600 MJ"), ("120 MJ", "8 years", "600 MJ")), ("lamp", ("4 MJ", "4 years", "500 MJ"), ("40 MJ", "10 years", "80 MJ")), ("shoes", ("20 MJ", "1 year", "0"), ("200 MJ", "2 years", "0")))


@figure("m3-14-check-repair-or-not", size=(FULL, 2.75), kind="drawing",
        alt="Three cards. Kettle: repair costs 5 megajoules and holds 4 years, a new one costs 120 and lives 8 years, both use 600 a year. Lamp: repair 4, holds 4 years, uses 500 a year; new 40, lives 10 years, uses 80 a year. Shoes: repair 20, holds 1 year; new 200, hold 2 years, no use.")
def repair(c):
    page(c, FULL, 2.75)
    for k, (name, old, new) in enumerate(THINGS):
        x = 0.1 + 4.47 * k
        card(c, x, 0.75, x + 4.32, 6.85)
        words(c, x + 1.15, 5.55, rf"\textbf{{{name}}}")
        for j, (head, ink, col) in enumerate((("repair", SCRAP, old), ("new", PULL, new))):
            u = x + 2.35 + 1.25 * j
            words(c, u, 4.0, head, colour=ink)
            for i, v in enumerate(col):
                words(c, u, 3.25 - 0.8 * i, v, colour=ink)
        for i, v in enumerate(("costs", "serves", ["use, for", "each year"])):
            words(c, x + 0.15, 3.25 - 0.8 * i, v, pos="right", gap=0, colour="mutedtext", line=0.42)
        c.segment((x + 0.15, 3.65), (x + 4.17, 3.65), color=METAL, width=0.7)
        x += 1.95
        soft = tint(METAL, 0.65)
        if k == 0:
            c.polygon([(x + 0.3, 4.7), (x + 1.5, 4.7), (x + 1.3, 6.1), (x + 0.5, 6.1)], color=METAL, width=1.2, fill=soft)
            c.path([(x + 1.35, 5.8), (x + 1.85, 5.7), (x + 1.8, 5.05), (x + 1.47, 4.95)], color=METAL, width=2.0)
            c.path([(x + 0.36, 5.1), (x + 0.02, 5.75), (x + 0.42, 5.55)], color=METAL, width=1.2)
            c.circle((x + 0.9, 6.22), 0.12, color=METAL, width=1.0, fill=soft)
        elif k == 1:
            c.polygon([(x + 0.5, 5.6), (x + 1.7, 5.6), (x + 1.4, 6.5), (x + 0.8, 6.5)], color=METAL, width=1.2, fill=tint("#CA8A04", 0.6))
            c.segment((x + 1.1, 5.6), (x + 1.1, 4.75), color=METAL, width=2.0)
            c.segment((x + 0.65, 4.7), (x + 1.55, 4.7), color=METAL, width=2.6)
        else:
            c.polygon([(x + 0.1, 4.75), (x + 1.95, 4.75), (x + 2.0, 5.1), (x + 1.6, 5.4), (x + 0.95, 5.6), (x + 0.8, 6.2), (x + 0.15, 6.2)], color=METAL, width=1.2, fill=soft)
            c.segment((x + 0.1, 4.75), (x + 1.95, 4.75), color=METAL, width=3.0)
            for i in range(3):
                c.segment((x + 0.85 + 0.25 * i, 5.75 - 0.12 * i), (x + 1.05 + 0.25 * i, 5.4 - 0.1 * i), color=METAL, width=1.0)
    says(c, 13.3, 0.3, "invented")
