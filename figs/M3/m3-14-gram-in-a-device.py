"""M3, Chapter 14, fig:las-gram. Six scarce metals of a phone, their places as an idea, their masses from a study of 2012 (embodied-energy)."""

from _m3_14 import (
    BACK,
    COPPER,
    FULL,
    GOLD,
    GREY,
    MARK,
    METAL,
    PULL,
    SCRAP,
    figure,
    page,
    says,
    tint,
    words,
)

VIOLET = "#7C3AED"
LEFT = (("indium", "0.007 g", "clear film", VIOLET, 5.75, (5.6, 5.6)), ("gold", "0.030 g", "contacts, chips", GOLD, 4.15, (5.75, 4.45)), ("neodymium", "0.050 g", "magnets", PULL, 1.75, (6.0, 1.6)))
RIGHT_ = (("palladium", "0.011 g", "board", COPPER, 5.75, (7.5, 5.05)), ("silver", "0.305 g", "board", GREY, 4.45, (7.7, 4.4)), ("cobalt", "6.3 g", "cell", SCRAP, 2.6, (7.35, 2.95)))


@figure("m3-14-gram-in-a-device", size=(FULL, 3.0), kind="drawing",
        alt="The outline of a phone with six labels. Indium, 0.007 grams, in the clear film. Gold, 0.030, on contacts and in chips. Neodymium, 0.050, in magnets. Palladium, 0.011, and silver, 0.305, on the board. Cobalt, 6.3 grams, in the cell.")
def gram(c):
    page(c, FULL, 3.0)
    c.rounded_rect(5.1, 0.7, 8.3, 7.1, 0.35, color=METAL, width=1.6, fill="white", layer=BACK)
    c.rounded_rect(5.3, 0.95, 8.1, 6.85, 0.22, color=VIOLET, width=1.4, fill=tint(VIOLET, 0.93), layer=BACK)
    c.rounded_rect(5.55, 4.0, 7.85, 5.4, 0.1, color="#15803D", width=1.0, fill=tint("#15803D", 0.75))
    for x, y in ((5.75, 4.45), (6.45, 4.25), (6.45, 4.85)):
        c.polygon([(x - 0.16, y - 0.16), (x + 0.16, y - 0.16), (x + 0.16, y + 0.16), (x - 0.16, y + 0.16)], color=GOLD, width=0.9, fill=tint(GOLD, 0.35))
    for x, y, ink in ((7.5, 5.05, COPPER), (7.15, 5.05, COPPER), (7.7, 4.4, GREY), (7.1, 4.4, GREY)):
        c.circle((x, y), 0.11, color=ink, width=0.9, fill=tint(ink, 0.35))
    c.rounded_rect(5.55, 2.15, 7.85, 3.75, 0.12, color=SCRAP, width=1.2, fill=tint(SCRAP, 0.7))
    for x in (6.0, 7.4):
        c.circle((x, 1.6), 0.32, color=PULL, width=1.2, fill=tint(PULL, 0.65))
    for rows, side in ((LEFT, 1), (RIGHT_, -1)):
        for name, much, where, ink, y, goal in rows:
            x = 0.4 if side == 1 else 9.55
            words(c, x, y + 0.23, rf"\textbf{{{name}}} {much}", pos="right", gap=0, colour=ink)
            words(c, x, y - 0.23, where, pos="right", gap=0, colour="mutedtext")
            c.segment((3.9 if side == 1 else 9.4, y), goal, color=ink, width=1.0, layer=MARK)
            c.circle(goal, 0.045, color=ink, width=0.5, fill=ink, layer=MARK)
    says(c, 13.2, 0.3, "drawn as an idea; masses of a phone of about 2010")
