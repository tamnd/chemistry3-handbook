"""F6, Chapter 12, fig:brd-one-sack. One sack of nitrogen at a fork. No source gives the widths of the two roads."""

from _f6_12 import (
    ARMY,
    FIELD,
    FULL,
    GREY,
    SOIL,
    SOURCE,
    box,
    ear,
    figure,
    page,
    rect,
    sack,
    say,
    tint,
)


@figure("f6-12-one-sack-two-roads", size=(FULL, 2.4), aspect="auto", kind="story",
        alt="A sack with the letter N stands where one road becomes two. The upper road goes to a field of wheat, the lower one to a building with a flag, the army. On both roads stands: share not known to us. At the fork stands a sign: a decision.")
def roads(c):
    page(c, FULL, 2.4)
    road = tint(SOIL, 0.72)
    for s, y in ((1, 4.55), (-1, 1.55)):
        up, low = 3.05 + (0.45 if s > 0 else -0.45), 3.05
        c.polygon([(2.4, low), (4.9, low), (6.9, y - s * 0.42), (10.5, y - s * 0.42), (10.5, y + s * 0.42), (6.6, y + s * 0.42), (4.5, up), (2.4, up)], color=None, fill=road)
        c.path([(2.4, up), (4.5, up), (6.6, y + s * 0.42), (10.5, y + s * 0.42)], color=SOIL, width=1.1)
        c.path([(4.9, 3.05), (6.9, y - s * 0.42), (10.5, y - s * 0.42)], color=SOIL, width=1.1)
        say(c, 8.6, y, "share not known to us", color=GREY)
    sack(c, 1.35, 1.75, ["N"], SOURCE, 2.1, 2.7)
    c.segment((5.05, 3.05), (6.6, 3.05), color=SOURCE, width=1.4)
    box(c, 6.6, 2.72, 9.1, 3.38, SOURCE, "white", 1.1)
    say(c, 7.85, 3.05, "a decision", color=SOURCE, size="small")
    c.polygon([(10.7, 3.65), (13.35, 3.65), (13.35, 4.0), (10.7, 4.0)], color=SOIL, fill=tint(SOIL, 0.55), width=0.8)
    for k in range(10):
        ear(c, 10.85 + 0.26 * k, 4.0, 1.25)
    say(c, 12.0, 5.75, "the field", color=FIELD, size="small")
    rect(c, 10.9, 0.75, 13.1, 1.75, ARMY, tint(ARMY, 0.85), 1.1)
    c.polygon([(10.7, 1.75), (13.3, 1.75), (12.0, 2.45)], color=ARMY, fill=tint(ARMY, 0.6), width=1.1)
    for x in (11.3, 12.0, 12.7):
        rect(c, x - 0.16, 1.05, x + 0.16, 1.45, ARMY, "white", 0.8)
    c.segment((12.0, 2.45), (12.0, 3.2), color=ARMY, width=1.1)
    c.polygon([(12.0, 3.2), (12.7, 3.05), (12.0, 2.85)], color=ARMY, fill=ARMY, width=0.6)
    say(c, 12.0, 0.36, "the army", color=ARMY, size="small")
