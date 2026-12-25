"""F6, Chapter 12, fig:brd-summary. A need, a salt, the air, two roads, a law."""

from _f6_12 import (
    ARMY,
    CREAM,
    FIELD,
    FULL,
    GREY,
    INK,
    SALT,
    SOIL,
    SOURCE,
    WOOD,
    bold,
    box,
    ear,
    figure,
    loaf,
    math,
    page,
    rect,
    sack,
    say,
    tint,
)


@figure("f6-12-summary-bread", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Four pictures in a row joined by arrows: a loaf, the need, 1898; a sack of salt from a desert, 1913; a works with two chimneys under a cloud marked N2, the air, 1913; then a sign with the words a decision. From the sign one arrow goes up to a field of wheat, bread, and one goes down to a building with a flag, war. "
            "Below the lower road lies a page: the law, 1899 to 1997.")
def bread(c):
    page(c, FULL, 2.6)
    y = 3.1
    loaf(c, 1.15, y - 0.35, 1.8)
    say(c, 1.15, y - 0.95, bold("a need"), size="small")
    say(c, 1.15, y - 1.4, "1898", color=GREY)
    sack(c, 4.0, y - 0.65, ["salt"], SALT, 1.6, 2.1)
    say(c, 4.0, y - 0.95, bold("a desert"), size="small")
    say(c, 4.0, y - 1.4, "exports of 1913", color=GREY)
    rect(c, 6.15, y - 0.6, 8.05, y + 0.25, INK, tint(INK if INK.startswith("#") else "#374151", 0.75), 1.1)
    for x in (6.5, 7.0):
        rect(c, x, y + 0.25, x + 0.24, y + 1.0, INK, tint("#374151", 0.6), 1.0)
    cloud = [(7.1 + 0.85 * math.cos(2 * math.pi * k / 60) * (1 + 0.08 * math.cos(7 * 2 * math.pi * k / 60)), y + 1.85 + 0.42 * math.sin(2 * math.pi * k / 60) * (1 + 0.12 * math.cos(7 * 2 * math.pi * k / 60))) for k in range(60)]
    c.polygon(cloud, color=SOURCE, fill=tint(SOURCE, 0.93), width=1.0)
    say(c, 7.1, y + 1.85, "$\\mathrm{N_2}$", color=SOURCE, size="small")
    say(c, 7.1, y - 0.95, bold("the air"), size="small")
    say(c, 7.1, y - 1.4, "a works of 1913", color=GREY)
    for a, b in ((2.2, 3.0), (5.0, 5.95), (8.2, 8.75)):
        c.path([(a, y), (b, y)], color=GREY, width=1.6, arrow="->")
    box(c, 8.85, y - 0.35, 10.75, y + 0.35, SOURCE, "white", 1.4)
    say(c, 9.8, y, "a decision", color=SOURCE, size="small")
    c.path([(9.9, y + 0.4), (10.9, y + 1.45)], color=FIELD, width=1.8, arrow="->")
    c.path([(9.9, y - 0.4), (10.9, y - 1.05)], color=ARMY, width=1.8, arrow="->")
    c.polygon([(11.1, 4.35), (13.35, 4.35), (13.35, 4.65), (11.1, 4.65)], color=SOIL, fill=tint(SOIL, 0.55), width=0.8)
    for k in range(9):
        ear(c, 11.25 + 0.245 * k, 4.65, 1.15)
    say(c, 12.22, 4.02, bold("bread"), color=FIELD, size="small")
    rect(c, 11.35, 1.55, 13.1, 2.25, ARMY, tint(ARMY, 0.85), 1.1)
    c.polygon([(11.2, 2.25), (13.25, 2.25), (12.22, 2.8)], color=ARMY, fill=tint(ARMY, 0.6), width=1.1)
    c.segment((12.22, 2.8), (12.22, 3.4), color=ARMY, width=1.1)
    c.polygon([(12.22, 3.4), (12.8, 3.27), (12.22, 3.1)], color=ARMY, fill=ARMY, width=0.6)
    say(c, 12.22, 1.25, bold("war"), color=ARMY, size="small")
    rect(c, 8.85, 0.1, 13.35, 0.85, WOOD, CREAM, 1.1)
    say(c, 11.1, 0.47, "a law: 1899, 1925, 1993", size="small")
