"""F6, Chapter 1, fig:fcm-two-fires. A wet, a dry and a fired cup, and what water does to each."""

from _f6_01 import CLAY, FIRE, FULL, GREY, SOURCE, figure, flames, page, say, tint

CUPS = ((2.0, "#8D6E5A", "wet"), (6.75, "#D8B89B", "dry"), (11.5, CLAY, "fired"))


def cup(c, x, y, colour, sag=0.0):
    out = [(x - 0.62, y), (x + 0.62, y), (x + 0.8 + 0.35 * sag, y + 1.5 - 0.75 * sag), (x - 0.8 - 0.2 * sag, y + 1.5 - 0.55 * sag)]
    c.polygon(out, color=colour, fill=tint(colour, 0.35), width=1.4)


@figure("f6-01-clay-in-two-fires", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Three cups of one clay. Between wet and dry an arrow with two heads, sun and water. From dry to fired an arrow with one head, fire. Under each cup "
            "stands what water does: the wet one sags, the dry one falls to mud, the fired one holds the water.")
def fires(c):
    page(c, FULL, 2.9)
    for k, (x, colour, name) in enumerate(CUPS):
        cup(c, x, 4.35, colour)
        say(c, x, 6.35, name, size="small")
        c.arrow((x, 3.95), (x, 3.0), color=SOURCE, width=1.4)
        say(c, x + 0.2, 3.5, "water", pos="right", color=SOURCE)
        if k == 0:
            cup(c, x, 1.3, colour, sag=1.0)
        elif k == 1:
            c.polygon([(x - 1.3, 1.3), (x + 1.3, 1.3), (x + 0.85, 1.55), (x + 0.3, 1.8), (x - 0.35, 1.72), (x - 0.9, 1.5)], color="#8D6E5A", fill=tint("#8D6E5A", 0.35),
                      width=1.2)
        else:
            cup(c, x, 1.3, colour)
            c.polygon([(x - 0.6, 1.45), (x + 0.6, 1.45), (x + 0.71, 2.45), (x - 0.71, 2.45)], color=None, fill=tint(SOURCE, 0.65))
        say(c, x, 0.8, ("it sags", "it falls to mud", "it holds the water")[k])
    c.path([(3.2, 5.1), (5.6, 5.1)], color=GREY, width=1.6, arrow="<->")
    say(c, 4.4, 5.45, "sun, and back", color=GREY)
    c.arrow((7.95, 5.1), (10.35, 5.1), color=FIRE, width=1.8)
    flames(c, 8.6, 9.6, 5.25, 0.75, 3)
    say(c, 9.15, 4.75, "no way back", color=FIRE)
    say(c, 6.75, 0.25, "wet and dry can change places as often as you like; fired is for ever", color=GREY)
